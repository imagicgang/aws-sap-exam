const TOKEN_KEY = "sap-c02-auth-v1";
const PENDING_KEY = "sap-c02-auth-pending-v1";

export async function loadAuthConfig() {
  try {
    const response = await fetch("/auth-config.json", { cache: "no-store" });
    if (response.ok) return await response.json();
  } catch { /* Local-only mode is available when no cloud config is installed. */ }
  return {};
}

function base64url(bytes) {
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function randomString(size = 48) {
  const bytes = crypto.getRandomValues(new Uint8Array(size));
  return base64url(bytes);
}

async function challengeFor(verifier) {
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(verifier));
  return base64url(new Uint8Array(digest));
}

function readTokens() {
  try {
    const value = JSON.parse(localStorage.getItem(TOKEN_KEY));
    return value?.accessToken && value?.expiresAt ? value : null;
  } catch { return null; }
}

function saveTokens(tokens) {
  localStorage.setItem(TOKEN_KEY, JSON.stringify(tokens));
}

export async function createAuth(config) {
  const configured = Boolean(config.cognitoDomain && config.clientId);
  const localAPI = ["localhost", "127.0.0.1"].includes(location.hostname) ? `${location.protocol}//${location.hostname}:8080` : "";
  let tokens = configured ? readTokens() : null;
  const redirectUri = `${location.origin}/`;
  const authorizeBase = String(config.cognitoDomain || "").replace(/\/$/, "");

  async function exchange(body) {
    const response = await fetch(`${authorizeBase}/oauth2/token`, {
      method: "POST",
      headers: { "content-type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams(body),
    });
    if (!response.ok) throw new Error("ลงชื่อเข้าใช้ไม่สำเร็จ");
    const value = await response.json();
    const existing = readTokens();
    tokens = {
      accessToken: value.access_token,
      idToken: value.id_token,
      refreshToken: value.refresh_token || existing?.refreshToken,
      expiresAt: Date.now() + Number(value.expires_in || 3600) * 1000,
    };
    saveTokens(tokens);
  }

  if (configured && new URLSearchParams(location.search).has("code")) {
    const query = new URLSearchParams(location.search);
    try {
      const pending = JSON.parse(localStorage.getItem(PENDING_KEY) || "null");
      if (!pending || !query.get("state") || query.get("state") !== pending.state) throw new Error("ตรวจสอบการลงชื่อเข้าใช้ไม่ผ่าน");
      await exchange({
        grant_type: "authorization_code", client_id: config.clientId,
        code: query.get("code"), redirect_uri: redirectUri, code_verifier: pending.verifier,
      });
      localStorage.removeItem(PENDING_KEY);
      history.replaceState(null, "", pending.returnTo || "/");
    } catch (error) {
      localStorage.removeItem(PENDING_KEY);
      history.replaceState(null, "", location.pathname);
      console.error(error);
    }
  }

  async function freshAccessToken() {
    if (!configured || !tokens) return null;
    if (tokens.expiresAt > Date.now() + 60_000) return tokens.accessToken;
    if (!tokens.refreshToken) { tokens = null; localStorage.removeItem(TOKEN_KEY); return null; }
    try {
      await exchange({ grant_type: "refresh_token", client_id: config.clientId, refresh_token: tokens.refreshToken });
      return tokens.accessToken;
    } catch {
      tokens = null;
      localStorage.removeItem(TOKEN_KEY);
      return null;
    }
  }

  async function request(path, method = "GET", body) {
    const accessToken = await freshAccessToken();
    if (!accessToken) throw new Error("หมดอายุการลงชื่อเข้าใช้ กรุณาเข้าสู่ระบบอีกครั้ง");
    const response = await fetch(`/api/${path}`, {
      method,
      headers: { authorization: `Bearer ${accessToken}`, ...(body ? { "content-type": "application/json" } : {}) },
      body: body ? JSON.stringify(body) : undefined,
      cache: "no-store",
    });
    if (response.status === 204) return { empty: true };
    if (response.status === 401 || response.status === 403) throw new Error("หมดอายุการลงชื่อเข้าใช้ กรุณาเข้าสู่ระบบอีกครั้ง");
    if (!response.ok) {
      const result = await response.json().catch(() => ({}));
      throw new Error(result.error || "เรียกใช้ API ไม่สำเร็จ");
    }
    return response.json();
  }

  async function askQuestion(payload) {
    if (localAPI) {
      const response = await fetch(`${localAPI}/api/ask`, {
        method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(payload),
      });
      const result = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error(result.error || "ขอคำตอบจาก AI ไม่สำเร็จ");
      return result;
    }
    return request("ask", "POST", payload);
  }

  return {
    configured,
    signedIn: Boolean(tokens),
    async signIn() {
      if (!configured) return;
      const verifier = randomString(64);
      const state = randomString(32);
      localStorage.setItem(PENDING_KEY, JSON.stringify({ verifier, state, returnTo: `${location.pathname}${location.search}` }));
      const challenge = await challengeFor(verifier);
      const query = new URLSearchParams({
        client_id: config.clientId, response_type: "code", scope: "openid email profile",
        redirect_uri: redirectUri, state, code_challenge_method: "S256", code_challenge: challenge,
      });
      location.assign(`${authorizeBase}/oauth2/authorize?${query}`);
    },
    async signOut() {
      localStorage.removeItem(TOKEN_KEY);
      tokens = null;
      if (configured) {
        const query = new URLSearchParams({ client_id: config.clientId, logout_uri: redirectUri });
        location.assign(`${authorizeBase}/logout?${query}`);
      }
    },
    getSession: () => request("session"),
    saveSession: (value) => request("session", "PUT", value),
    deleteSession: () => request("session", "DELETE"),
    askQuestion,
  };
}
