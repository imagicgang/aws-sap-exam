import { createAuth, loadAuthConfig } from "./auth.js";

const themeButton = document.getElementById("theme-toggle");
function applyTheme(theme) {
  const dark = theme === "dark";
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  themeButton.textContent = dark ? "☀️ ธีมสว่าง" : "🌙 ธีมมืด";
  themeButton.setAttribute("aria-pressed", String(dark));
  document.querySelector('meta[name="theme-color"]').content = dark ? "#101722" : "#f5f6f8";
}
applyTheme(document.documentElement.dataset.theme);
themeButton.addEventListener("click", () => {
  const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  applyTheme(next);
  try { localStorage.setItem("sap-theme", next); } catch (_) {}
});

const SESSION_KEY = "sap-c02-practice-session-v1";
const response = await fetch("/data/questions.json?v=practice-mode-2");
if (!response.ok) throw new Error("โหลดคลังข้อสอบไม่สำเร็จ");
const questions = await response.json();
const byId = new Map(questions.map((q) => [q.id, q]));
document.getElementById("nav-total").textContent = questions.length;
document.querySelector(".sidebar-subtitle").textContent = `ครบ ${questions.length} ข้อ · เลือกทำตามจังหวะของคุณ`;
const requestedId = Number(new URLSearchParams(location.search).get("q"));
const deepLinkId = Number.isInteger(requestedId) && requestedId >= 1 && requestedId <= questions.length ? requestedId : null;

function loadSession() {
  try {
    const value = JSON.parse(localStorage.getItem(SESSION_KEY));
    if (value?.version === 1 && value.responses && typeof value.responses === "object") {
      return { current: deepLinkId || (validId(value.current) ? value.current : 1), responses: value.responses };
    }
  } catch { /* A malformed local session starts fresh. */ }
  return { current: deepLinkId || 1, responses: {} };
}
function validId(id) { return Number.isInteger(id) && id >= 1 && id <= questions.length; }
let session = loadSession();
const VIEW_KEY = "sap-view-mode";
const VIEW_MODES = ["answer", "normal", "practice"];
// answer = เฉลยทันที (ค่าเริ่มต้น), normal = แสดงผลที่เคยทำ, practice = ซ่อนผลเดิมจนกว่าจะทำซ้ำ
let viewMode = (() => { try { const v = localStorage.getItem(VIEW_KEY); return VIEW_MODES.includes(v) ? v : "answer"; } catch { return "answer"; } })();
// Practice mode hides answers saved before this page load; `attemptedThisLoad` keeps answers made in this visit visible.
const hiddenPrior = new Set();
const attemptedThisLoad = new Set();
const cloudAuth = await createAuth(await loadAuthConfig());
let cloudReady = false;
let syncTimer;
if (cloudAuth.signedIn) {
  try {
    const remote = await cloudAuth.getSession();
    if (remote && !remote.empty && remote.version === 1 && remote.responses && typeof remote.responses === "object") {
      session = { current: deepLinkId || (validId(remote.current) ? remote.current : session.current), responses: remote.responses };
      localStorage.setItem(SESSION_KEY, JSON.stringify({ version: 1, ...session }));
    } else if (remote?.empty) {
      await cloudAuth.saveSession({ version: 1, current: session.current, responses: session.responses });
    }
    cloudReady = true;
  } catch (error) {
    console.warn(error);
  }
}
let toastTimer;

const el = (id) => document.getElementById(id);
const grid = el("question-grid");
const optionContainer = el("options");
const reviewPanel = el("review-panel");
const aiChat = el("ai-chat");
const aiInput = el("ai-input");
const aiSubmit = el("ai-submit");
const aiMessages = [];
let aiQuestionId = null;
let aiPending = false;
let aiError = "";
const localPreview = ["localhost", "127.0.0.1"].includes(location.hostname);
const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const fmt = (value) => escapeHtml(value).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/\n/g, "<br>");

function renderAIChat() {
  aiChat.replaceChildren();
  if (!aiMessages.length && !aiPending && !aiError) {
    const empty = document.createElement("p");
    empty.className = "ai-empty";
    empty.textContent = "สงสัยตรงไหนของโจทย์นี้? พิมพ์ถามได้เลย";
    aiChat.append(empty);
  }
  for (const item of aiMessages) {
    const bubble = document.createElement("div");
    bubble.className = `ai-message ${item.role}`;
    const heading = document.createElement("strong");
    heading.textContent = item.role === "user" ? "คุณ" : "AI";
    const content = document.createElement("p");
    content.textContent = item.text;
    bubble.append(heading, content);
    aiChat.append(bubble);
  }
  if (aiPending || aiError) {
    const bubble = document.createElement("div");
    bubble.className = `ai-message assistant${aiError ? " error" : ""}`;
    const heading = document.createElement("strong");
    heading.textContent = aiError ? "แจ้งเตือน" : "AI กำลังคิด";
    const content = document.createElement("p");
    content.textContent = aiError || "กำลังหาคำตอบให้…";
    bubble.append(heading, content);
    aiChat.append(bubble);
  }
  aiChat.scrollTop = aiChat.scrollHeight;
}

function aiContextFor(q) {
  const study = q.study || {};
  return JSON.stringify({
    question: q.stem,
    choices: q.options,
    answer: q.answers,
    sourceExplanation: q.explanation,
    thaiExplanation: {
      question: study.stemTh,
      choices: study.optionsTh,
      answer: study.answerTh,
      distractors: study.distractorsTh,
      shortNote: study.shortNoteTh,
      overview: study.overviewTh,
      memoryTip: study.memoryTipTh,
      glossary: study.sourceGlossaryTh,
    },
  });
}

function save() {
  localStorage.setItem(SESSION_KEY, JSON.stringify({ version: 1, current: session.current, responses: session.responses }));
  el("save-label").textContent = cloudAuth.signedIn ? "บันทึกในเครื่องแล้ว · กำลัง sync" : "บันทึกในเครื่องแล้ว";
  if (cloudAuth.signedIn && cloudReady) {
    clearTimeout(syncTimer);
    syncTimer = setTimeout(async () => {
      try {
        await cloudAuth.saveSession({ version: 1, current: session.current, responses: session.responses });
        el("save-label").textContent = "บันทึกและ sync แล้ว";
      } catch (error) {
        el("save-label").textContent = "บันทึกในเครื่องแล้ว · sync ไม่สำเร็จ";
        console.warn(error);
      }
    }, 450);
  }
}
function responseFor(id) {
  const response = session.responses[id] || { selected: [], submitted: false, correct: false };
  const question = byId.get(id);
  return { ...response, correct: Boolean(response.submitted && question && exactMatch(response.selected, question.answers)) };
}
function exactMatch(a, b) { return a.length === b.length && a.every((x) => b.includes(x)); }
function markEntry(id) {
  if (viewMode !== "practice" || attemptedThisLoad.has(id)) return;
  const stored = session.responses[id];
  if (stored?.submitted || stored?.selected?.length) hiddenPrior.add(id);
}
function answerView(id) {
  const s = responseFor(id);
  return { ...s, submitted: true, correct: exactMatch(s.selected, byId.get(id).answers) };
}
function displayResponseFor(id) {
  if (viewMode === "practice" && hiddenPrior.has(id)) return { selected: [], submitted: false, correct: false };
  return responseFor(id);
}

function renderGrid() {
  const frag = document.createDocumentFragment();
  let answered = 0, correct = 0, wrong = 0;
  questions.forEach((q) => {
    const r = responseFor(q.id);
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `q-chip${q.id === session.current ? " current" : ""}${r.submitted ? (r.correct ? " correct" : " wrong") : ""}`;
    btn.textContent = q.label || q.id;
    btn.setAttribute("aria-label", `ข้อ ${q.label || q.id}${r.submitted ? r.correct ? " ตอบถูก" : " ตอบผิด" : r.selected.length ? " เลือกคำตอบแล้ว" : " ยังไม่ทำ"}`);
    btn.setAttribute("aria-current", q.id === session.current ? "true" : "false");
    btn.addEventListener("click", () => goTo(q.id));
    frag.append(btn);
    if (r.selected.length) answered++;
    if (r.submitted && r.correct) correct++;
    else if (r.submitted) wrong++;
  });
  grid.replaceChildren(frag);
  el("progress-fraction").textContent = `${answered} / ${questions.length}`;
  el("progress-bar").style.width = `${answered / questions.length * 100}%`;
  el("correct-count").textContent = correct;
  el("wrong-count").textContent = wrong;
  const scored = correct + wrong;
  const accuracy = scored ? (correct / scored) * 100 : 0;
  el("correct-percentage").textContent = `(${accuracy.toFixed(2)}% / 100.00%)`;
  el("answered-count").textContent = `${answered} ทำแล้ว`;
}

function splitOverview(value) {
  return String(value || "")
    .split(/\s*(?:→|;|\n|(?<=[.!?])\s+)\s*/)
    .map((part) => part.trim())
    .filter(Boolean);
}

function transitionLabel(from, to) {
  const source = String(from).toLowerCase();
  const target = String(to).toLowerCase();
  const pair = `${source} ${target}`;
  if (/notification|sns|แจ้งเตือน/.test(target)) return "ส่ง failure event ไปยัง subscriber";
  if (/codepipeline/.test(target)) return "เริ่มหรือประสาน pipeline stages";
  if (/jenkins|codebuild|build|test/.test(target)) return "ส่ง source/artifact ไป build และทดสอบ";
  if (/codedeploy|green fleet|green environment/.test(target)) return "deploy version ใหม่ใน environment ที่เตรียมไว้";
  if (/traffic shift|listener|target group/.test(target)) return "ตรวจ health แล้วค่อยเปลี่ยน traffic";
  if (/rollback/.test(target)) return "เมื่อ validation/alarm ไม่ผ่าน ให้ย้อน traffic/version";
  if (/github/.test(source) && /codepipeline/.test(target)) return "webhook แจ้งเมื่อมี repository change";
  if (/direct connect|transit gateway/.test(target)) return "ส่ง DNS query ผ่าน private network";
  if (/inbound resolver/.test(target)) return "ส่ง DNS query เข้าสู่ AWS Resolver";
  if (/inbound resolver/.test(source) && /private hosted zone/.test(target)) return "resolve ชื่อจาก private DNS zone";
  if (/route 53/.test(source) && /api|endpoint|region/.test(target)) return "DNS เลือก endpoint/Region ตาม routing policy";
  if (/health check/.test(source) && /failover|secondary|สำรอง/.test(target)) return "ส่ง traffic ไปปลายทางสำรองเมื่อ health check fail";
  if (/cloudwatch/.test(source) && /alarm|lambda|autoscaling|scaling/.test(target)) return "ส่ง metric/alarm เพื่อเรียก action";
  if (/scaling|capacity|asg/.test(target)) return "ปรับ capacity ตามโหลดหรือเวลาที่กำหนด";
  if (/dlq|dead-letter/.test(target)) return "ส่งต่อเมื่อประมวลผลซ้ำแล้วยังไม่สำเร็จ";
  if (/health|failover|ล้มเหลว|สำรอง/.test(target)) return "ตรวจสถานะแล้วเลือกเส้นทางสำรอง";
  if (/queue|sqs|message/.test(target)) return "ส่ง event/message เข้า queue";
  if (/queue|sqs|message/.test(source)) return "อ่าน message ไปประมวลผล";
  if (/global table|replicat|จำลองข้อมูล/.test(target)) return "จำลองข้อมูลระหว่าง Region";
  if (/route 53|dns/.test(target)) return "ค้นหา DNS และเลือกปลายทาง";
  if (/endpoint|nat gateway|s3/.test(target)) return /endpoint/.test(source) ? "ส่งคำขอไปยัง S3 ผ่าน endpoint" : "ส่ง S3 traffic ผ่านเส้นทางที่กำหนด";
  if (/cloudtrail|audit|บันทึก/.test(target)) return "ส่งเหตุการณ์เพื่อ audit";
  return "ส่งต่อไปยังขั้นตอนถัดไป";
}

function detailScore(label, candidate, terms) {
  const labelWords = new Set(String(label).toLowerCase().match(/[a-z][a-z0-9-]{2,}/g) || []);
  const candidateText = String(candidate).toLowerCase();
  const ignored = new Set(["the", "and", "for", "with", "from", "into", "when", "then", "that", "this", "their", "using", "use", "via", "into", "onto", "from"]);
  let score = 0;
  for (const word of labelWords) if (!ignored.has(word) && candidateText.includes(word)) score += Math.min(word.length, 12);
  for (const term of terms || []) {
    const normalized = term.toLowerCase();
    if (normalized.length > 3 && String(label).toLowerCase().includes(normalized) && candidateText.includes(normalized)) score += normalized.length * 2;
  }
  return score;
}

function renderLayeredDiagram(diagram) {
  const arrow = '<svg class="ld-arrow" aria-hidden="true" viewBox="0 0 12 14"><path d="M6 0v11M2.5 8 6 12l3.5-4"/></svg>';
  const nodeChain = (nodes) => nodes.map((node, index) => `${index ? `<div class="ld-via">${arrow}<small>${escapeHtml(node.via || "")}</small></div>` : ""}<div class="ld-node"><h5>${escapeHtml(node.title)}</h5>${node.detail ? `<p>${escapeHtml(node.detail)}</p>` : ""}</div>`).join("");
  const groupMarkup = (group) => `<div class="ld-group ld-group-${group.status === "new" ? "new" : "existing"}"><div class="ld-group-head"><b>${escapeHtml(group.label)}</b>${group.tag ? `<em>${escapeHtml(group.tag)}</em>` : ""}</div>${nodeChain(group.nodes || [])}</div>`;
  const layers = diagram.layers.map((layer, index) => `<section class="ld-layer ld-${escapeHtml(layer.tone || "source")}"><header class="ld-layer-head"><span>${index + 1}</span><strong>${escapeHtml(layer.label)}</strong></header><div class="ld-groups ld-groups-${layer.groups.length}">${layer.groups.map(groupMarkup).join("")}</div></section>${diagram.links?.[index] ? `<div class="ld-link">${arrow}<span>${escapeHtml(diagram.links[index])}</span></div>` : ""}`).join("");
  return `<div class="ld-stack">${layers}</div>${diagram.footnote ? `<p class="ld-footnote">${escapeHtml(diagram.footnote)}</p>` : ""}`;
}

function renderArchitectureDiagram(q, study) {
  const flow = study.overviewFlow?.length ? study.overviewFlow : splitOverview(study.overviewTh);
  const details = splitOverview(study.overviewTh);
  const candidates = [...new Set(details)];
  const assignments = new Map();
  const pairs = flow.flatMap((item, index) => candidates.map((candidate, candidateIndex) => ({
    index, candidateIndex, score: detailScore(item, candidate, study.sourceTermsEn),
  }))).sort((a, b) => b.score - a.score);
  const usedNodes = new Set();
  const usedCandidates = new Set();
  for (const pair of pairs) {
    if (pair.score < 4 || usedNodes.has(pair.index) || usedCandidates.has(pair.candidateIndex)) continue;
    assignments.set(pair.index, candidates[pair.candidateIndex]);
    usedNodes.add(pair.index);
    usedCandidates.add(pair.candidateIndex);
  }

  const controlPattern = /scheduled.{0,18}scaling|predictive.{0,18}scaling|notification|แจ้งเตือน|sns .*fail|build notification/i;
  const indexedFlow = flow.map((title, index) => ({ title, index, detail: assignments.get(index) || "" }));
  const controlFlow = indexedFlow.filter((node) => controlPattern.test(node.title));
  const primaryFlow = indexedFlow.filter((node) => !controlPattern.test(node.title));
  const nodeMarkup = (node, control = false) => {
    const title = String(node.title).split(/\s*→\s*/).map((part) => `<span>${escapeHtml(part)}</span>`).join('<span class="diagram-inline-arrow" aria-hidden="true">→</span>');
    const normalized = `${node.title} ${node.detail}`.toLowerCase();
    const matchingTerms = (study.sourceTermsEn || []).filter((term) => term.length > 2 && !/^(amazon|aws|highest|lowest|least|most|all|on-demand)$/i.test(term) && normalized.includes(term.toLowerCase())).sort((a, b) => b.length - a.length).slice(0, 4);
    const serviceKey = String(node.title).toLowerCase();
    const shortLabel = /codepipeline/.test(serviceKey) ? "CP" : /codedeploy/.test(serviceKey) ? "CD" : /codebuild/.test(serviceKey) ? "CB" : /jenkins/.test(serviceKey) ? "CI" : /github/.test(serviceKey) ? "GH" : /sns/.test(serviceKey) ? "SNS" : /route\s*53/.test(serviceKey) ? "R53" : /s3/.test(serviceKey) ? "S3" : /lambda/.test(serviceKey) ? "λ" : /dynamodb/.test(serviceKey) ? "DB" : /cloudwatch/.test(serviceKey) ? "CW" : /alb|load balancer/.test(serviceKey) ? "ALB" : String(node.title).replace(/[^A-Za-z0-9]/g, "").slice(0, 3).toUpperCase() || "AWS";
    return `<article class="diagram-node ${control ? "diagram-control-node" : ""}">
      <span class="diagram-step">${escapeHtml(shortLabel)}</span>
      <div class="diagram-node-body"><h4>${title}</h4>${node.detail ? `<p>${escapeHtml(node.detail)}</p>` : ""}${matchingTerms.length ? `<div class="diagram-terms">${matchingTerms.map((term) => `<span>${escapeHtml(term)}</span>`).join("")}</div>` : ""}</div>
    </article>`;
  };
  const downArrow = '<svg class="diagram-arrow-down" aria-hidden="true" viewBox="0 0 12 12"><path d="M6 0v9M2.5 6.5 6 10l3.5-3.5"/></svg>';
  const chainMarkup = (nodes) => nodes.map((node, index) => `${index ? `<div class="diagram-connector">${downArrow}<small>${escapeHtml(transitionLabel(nodes[index - 1].title, node.title))}</small></div>` : ""}${nodeMarkup(node)}`).join("");
  const primaryMarkup = primaryFlow.length ? `<div class="diagram-sequence">${chainMarkup(primaryFlow)}</div>` : "";
  const knownEventSchedule = controlFlow.some((node) => /scheduled.{0,18}scaling/i.test(node.title)) && /date and time|schedule/i.test(q.stem);
  const eventTrigger = knownEventSchedule ? `<article class="diagram-node diagram-trigger-node"><span class="diagram-step">↻</span><div class="diagram-node-body"><h4>กำหนดการ Event ที่ทราบล่วงหน้า</h4><p>ใช้วันและเวลาของ Event เป็น trigger สำหรับการเตรียม capacity ก่อนช่วงที่มี traffic สูง</p></div></article><div class="diagram-connector diagram-connector-control"><span aria-hidden="true">↓</span><small>เรียก scheduled scaling ก่อน Event</small></div>` : "";
  const notificationFlow = controlFlow.filter((node) => /notification|sns|แจ้งเตือน/i.test(`${node.title} ${node.detail}`));
  const recoveryFlow = controlFlow.filter((node) => !notificationFlow.includes(node) && !/scheduled.{0,18}scaling|predictive.{0,18}scaling/i.test(node.title));
  const controlPath = (heading, intro, nodes, className = "") => nodes.length ? `<section class="diagram-control-branch ${className}"><h4>${heading}</h4><p class="diagram-branch-intro">${intro}</p><div class="diagram-path-nodes">${nodes.map((node, index) => `${index ? `<div class="diagram-connector diagram-connector-control"><span aria-hidden="true">→</span><small>${escapeHtml(transitionLabel(nodes[index - 1].title, node.title))}</small></div>` : ""}${nodeMarkup(node, true)}`).join("")}</div></section>` : "";
  const notificationMarkup = controlPath("แจ้งเตือนเมื่อ build ล้มเหลว", "เส้นทาง event แยกจาก traffic ของผู้ใช้", notificationFlow, "diagram-notification-branch");
  const recoveryMarkup = controlPath("ตรวจสอบและกู้คืน", "หาก health check หรือ alarm ไม่ผ่าน ให้คง traffic เดิมหรือ rollback", recoveryFlow, "diagram-recovery-branch");
  const triggerMarkup = eventTrigger ? `<section class="diagram-control-path"><div class="diagram-path-heading"><span aria-hidden="true">↳</span><strong>Trigger ที่กำหนดไว้ล่วงหน้า</strong></div>${eventTrigger}</section>` : "";
  const hasBlueGreen = /blue\s*[/&-]\s*green|blue/gi.test(flow.join(" ") + " " + study.overviewTh) && /green/i.test(flow.join(" ") + " " + study.overviewTh);
  const blueGreenMarkup = hasBlueGreen ? `<section class="diagram-bluegreen"><div class="diagram-bluegreen-heading"><strong>Blue/Green: แยกเวอร์ชันเดิมกับเวอร์ชันใหม่</strong><span>deploy และตรวจสอบก่อนย้ายผู้ใช้</span></div><div class="diagram-bluegreen-lanes"><article class="diagram-lane diagram-lane-blue"><h4>Blue · เวอร์ชันเดิม</h4><p>รับ production traffic ระหว่างติดตั้งและตรวจ Green</p></article><div class="diagram-lane-switch"><span aria-hidden="true">→</span><small>ผ่าน health check<br>จึงย้าย traffic</small></div><article class="diagram-lane diagram-lane-green"><h4>Green · เวอร์ชันใหม่</h4><p>deploy แล้วตรวจ health ก่อนรับ traffic</p></article></div><p class="diagram-bluegreen-rollback">หากพบปัญหา → rollback โดยสลับ traffic กลับไป Blue</p></section>` : "";
  const flowText = flow.join(" ");
  const sharedVpcDns = /private hosted zone/i.test(flowText) && /inbound resolver/i.test(flowText) && /ทุก VPC|แต่ละ VPC|all VPCs|all the VPCs/i.test(`${study.stemTh} ${study.overviewTh}`);
  const groupedTopologyMarkup = sharedVpcDns ? `<section class="diagram-topology"><h4>สองเส้นทางใช้ DNS zone เดียวกัน</h4><div class="diagram-topology-branches"><div class="diagram-topology-branch"><strong>ระบบภายในองค์กร</strong><p>On-premises DNS <span>↓</span> Direct Connect + Transit Gateway <span>↓</span> Inbound Resolver <span>↓</span> Private hosted zone</p></div><div class="diagram-topology-branch"><strong>Workload ในทุก VPC</strong><p>VPC workloads <span>→</span> Private hosted zone ที่ associate ไว้กับทุก VPC</p></div></div></section>` : "";
  const controlMarkup = `${groupedTopologyMarkup}${controlFlow.length ? `<div class="diagram-support-grid${blueGreenMarkup ? "" : " diagram-support-single"}">${notificationMarkup}${blueGreenMarkup}</div>${recoveryMarkup}${triggerMarkup}` : blueGreenMarkup}`;
  const fallbackMarkup = !flow.length ? `<article class="diagram-node diagram-start"><span class="diagram-step">01</span><div class="diagram-node-body"><h4>แนวทางตามเฉลย</h4><p>${escapeHtml(study.overviewTh || study.answerTh || "ดูขั้นตอนเฉลยด้านล่าง")}</p></div></article>` : "";
  const answerMarkup = q.answers.map((letter) => {
    const option = q.options.find((item) => item.letter === letter);
    const detail = study.optionsTh?.[letter] || option?.text || "";
    return `<article class="diagram-action"><span>${escapeHtml(letter)}</span><p>${fmt(detail)}</p></article>`;
  }).join("");

  return `<div class="architecture-diagram">
    <div class="diagram-heading"><span class="diagram-kicker">ARCHITECTURE / DATA FLOW</span><strong>ภาพการทำงานตามเฉลย</strong></div>
    <div class="diagram-boundary"><div class="diagram-boundary-label">องค์ประกอบและเส้นทางข้อมูล</div>
      ${study.diagram?.layers?.length ? renderLayeredDiagram(study.diagram) : `<div class="diagram-flow">${primaryMarkup || fallbackMarkup}</div>
      ${controlMarkup}`}
      <div class="diagram-implementation"><h4>รายละเอียดการตั้งค่าจากคำตอบที่ถูก</h4><div class="diagram-actions">${answerMarkup}</div></div>
    </div>
  </div>`;
}

function renderReview(q, r) {
  if (!r.submitted) {
    reviewPanel.classList.add("hidden");
    reviewPanel.replaceChildren();
    return;
  }
  const correct = r.correct;
  const correctText = q.answers.join(", ");
  const study = q.study;
  const studySections = study ? `
      <section class="review-section"><h3>แปลโจทย์</h3><p>${fmt(study.stemTh)}</p></section>
      <section class="review-section"><h3>แปลตัวเลือก</h3><div class="translated-options">${q.options.map((option) => `<div class="translated-option"><strong>${escapeHtml(option.letter)}</strong><div><p class="english-choice">${fmt(option.text)}</p><p class="thai-choice">${fmt(study.optionsTh?.[option.letter] || "ยังไม่มีคำแปลของตัวเลือกนี้")}</p></div></div>`).join("")}</div></section>
      <section class="review-section"><h3>เฉลยและเหตุผล</h3><p>${fmt(study.answerTh)}</p></section>
      <section class="review-section"><h3>ทำไมตัวเลือกอื่นไม่เหมาะ</h3><div class="distractor-list">${q.options.filter((option) => !q.answers.includes(option.letter)).map((option) => `<p><strong>${escapeHtml(option.letter)}.</strong> ${fmt(study.distractorsTh?.[option.letter] || "ยังไม่มีคำอธิบายตัวเลือกนี้")}</p>`).join("")}</div></section>
      <section class="review-section"><h3>Short Note</h3><p>${fmt(study.shortNoteTh)}</p>${study.sourceGlossaryTh?.length ? `<div class="source-glossary"><h4>ศัพท์เฉพาะจากโจทย์และตัวเลือก</h4><dl>${study.sourceGlossaryTh.map(({term, meaning}) => `<div><dt>${escapeHtml(term)}</dt><dd>${escapeHtml(meaning)}</dd></div>`).join("")}</dl></div>` : ""}</section>
      <section class="review-section"><h3>Overview</h3><p>${fmt(study.overviewTh)}</p>${renderArchitectureDiagram(q, study)}</section>
      <section class="review-section memory-tip"><h3>จำสั้น ๆ</h3><p>${fmt(study.memoryTipTh)}</p></section>
      ${study.sourceCaveatTh ? `<p class="source-caveat">${fmt(study.sourceCaveatTh)}</p>` : ""}
      ${study.references?.length ? `<section class="review-section"><h3>เอกสารอ้างอิง AWS</h3><ul class="references-list">${study.references.map((ref) => /^https:\/\/docs\.aws\.amazon\.com\//.test(ref.url) ? `<li><a href="${escapeHtml(ref.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(ref.label)}</a></li>` : "").join("")}</ul></section>` : ""}
      <details class="source-details"><summary>ดูคำอธิบายภาษาอังกฤษจาก PDF</summary><p>${fmt(q.explanation)}</p></details>
    ` : `
      <section class="review-section"><h3>คำอธิบายจากชุดข้อสอบ</h3><p class="source-explanation">${fmt(q.explanation)}</p></section>
      <p class="translation-note">เนื้อหาแปลไทยและคำอธิบายตามรูปแบบ SKILL.md สำหรับข้อนี้ยังอยู่ระหว่างจัดทำ</p>
    `;
  reviewPanel.classList.remove("hidden");
  reviewPanel.innerHTML = `
    <div class="review-top ${correct ? "is-correct" : "is-wrong"}">
      <span class="result-icon">${correct ? "✓" : "×"}</span>
      <div><p class="result-title">${correct ? "ตอบถูกต้อง" : "ยังไม่ถูก ลองทบทวนเหตุผล"}</p><div class="result-answer">เฉลย: ${escapeHtml(correctText)} · คุณเลือก: ${escapeHtml(r.selected.join(", ") || "ไม่ได้เลือก")}</div></div>
    </div>
    <div class="review-body">
      ${studySections}
    </div>`;
}

function render() {
  const q = byId.get(session.current);
  if (aiQuestionId !== q.id) {
    aiQuestionId = q.id;
    aiMessages.splice(0, aiMessages.length);
    aiError = "";
  }
  el("ai-context-label").textContent = `ถามเพิ่มเติมเกี่ยวกับข้อ ${q.label || q.id} ได้เลย`;
  renderAIChat();
  const stored = responseFor(q.id);
  const r = viewMode === "answer" ? answerView(q.id) : displayResponseFor(q.id);
  const letters = q.options.map((o) => o.letter);
  el("question-position").textContent = q.label ? `QUESTION ${q.label} (ลำดับ ${q.id}) OF ${questions.length}` : `QUESTION ${q.id} OF ${questions.length}`;
  el("question-number").textContent = `QUESTION ${q.label || String(q.id).padStart(3, "0")}`;
  el("question-stem").textContent = q.stem;
  el("question-type").textContent = q.selectCount > 1 ? `เลือก ${q.selectCount} คำตอบ` : "เลือก 1 คำตอบ";
  el("select-hint").textContent = q.selectCount > 1 ? `เลือกให้ครบ ${q.selectCount} ข้อจึงจะส่งคำตอบได้` : "เลือกคำตอบที่ถูกต้องที่สุดหนึ่งข้อ";
  el("source-warning").textContent = q.sourceNote || "";
  el("source-warning").classList.toggle("hidden", !q.sourceNote);
  el("answered-badge").classList.toggle("hidden", !stored.submitted);
  el("reset-question-button").classList.toggle("hidden", !r.selected.length);
  el("nav-current").textContent = q.label || q.id;
  el("previous-button").disabled = q.id === 1;
  el("next-button").disabled = q.id === questions.length;

  optionContainer.replaceChildren();
  q.options.forEach((option) => {
    const selected = r.selected.includes(option.letter);
    const label = document.createElement("label");
    label.className = "option";
    if (selected) label.classList.add("selected");
    if (r.submitted && q.answers.includes(option.letter)) label.classList.add("correct");
    if (r.submitted && selected && !q.answers.includes(option.letter)) label.classList.add("incorrect");
    const input = document.createElement("input");
    input.type = q.selectCount > 1 ? "checkbox" : "radio";
    input.name = `answer-${q.id}`;
    input.value = option.letter;
    input.checked = selected;
    input.disabled = r.submitted;
    input.addEventListener("change", () => {
      const current = displayResponseFor(q.id);
      hiddenPrior.delete(q.id);
      if (input.type === "radio") current.selected = [option.letter];
      else current.selected = input.checked ? [...current.selected, option.letter] : current.selected.filter((x) => x !== option.letter);
      current.submitted = false;
      current.correct = false;
      session.responses[q.id] = current;
      save(); render();
    });
    const mark = document.createElement("span");
    mark.className = "option-mark";
    mark.textContent = option.letter;
    const text = document.createElement("span");
    text.className = "option-text";
    text.textContent = option.text;
    label.append(input, mark, text);
    optionContainer.append(label);
  });
  el("selection-note").textContent = viewMode === "answer" ? "โหมดเฉลย · คำตอบที่ถูกไฮไลต์สีเขียว" : r.submitted ? "ส่งคำตอบแล้ว · คำตอบถูกไฮไลต์สีเขียว" : r.selected.length ? `เลือกแล้ว ${r.selected.length}${q.selectCount > 1 ? ` / ${q.selectCount}` : ""} คำตอบ` : "เลือกคำตอบเพื่อเริ่มทำข้อนี้";
  el("submit-button").disabled = r.submitted || r.selected.length !== q.selectCount;
  renderReview(q, r);
  renderGrid();
}

function goTo(id) {
  if (!validId(id)) return;
  session.current = id;
  markEntry(id);
  save();
  history.replaceState(null, "", `?q=${id}`);
  render();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

el("submit-button").addEventListener("click", () => {
  const q = byId.get(session.current);
  const r = responseFor(q.id);
  if (r.selected.length !== q.selectCount) return;
  r.submitted = true;
  r.correct = exactMatch(r.selected, q.answers);
  hiddenPrior.delete(q.id);
  attemptedThisLoad.add(q.id);
  session.responses[q.id] = r;
  save(); render();
  if (q.id < questions.length) el("next-button").focus({ preventScroll: true });
});
el("reset-question-button").addEventListener("click", () => {
  const q = byId.get(session.current);
  if (!session.responses[q.id]) return;
  if (!confirm(`รีเซ็ตคำตอบข้อ ${q.id} หรือไม่?`)) return;
  delete session.responses[q.id];
  save();
  render();
  showToast(`รีเซ็ตข้อ ${q.id} แล้ว`);
});
el("previous-button").addEventListener("click", () => goTo(session.current - 1));
el("next-button").addEventListener("click", () => goTo(session.current + 1));
el("ai-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = aiInput.value.trim();
  if (!message || aiPending) return;
  if (!localPreview && cloudAuth.configured && !cloudAuth.signedIn) {
    aiError = "เข้าสู่ระบบก่อนใช้ AI เพื่อยืนยันบัญชีของคุณ";
    renderAIChat();
    return;
  }
  const questionId = session.current;
  const history = aiMessages.slice(-6);
  aiMessages.push({ role: "user", text: message });
  while (aiMessages.length > 8) aiMessages.shift();
  aiInput.value = "";
  aiPending = true;
  aiError = "";
  aiSubmit.disabled = true;
  aiSubmit.textContent = "กำลังตอบ…";
  renderAIChat();
  try {
    const result = await cloudAuth.askQuestion({ message, context: aiContextFor(byId.get(questionId)), history });
    if (aiQuestionId === questionId) aiMessages.push({ role: "assistant", text: result.answer });
  } catch (error) {
    if (aiQuestionId === questionId) aiError = localPreview && error instanceof TypeError
      ? "เชื่อมต่อ local API ไม่ได้ เปิด back-end ด้วย OPENAI_API_KEY แล้วลองใหม่"
      : error.message || "ถาม AI ไม่สำเร็จ ลองอีกครั้ง";
  } finally {
    aiPending = false;
    aiSubmit.disabled = false;
    aiSubmit.innerHTML = 'ถาม AI <span aria-hidden="true">→</span>';
    renderAIChat();
  }
});
el("reset-button").addEventListener("click", () => {
  if (!confirm("ล้างคำตอบและความคืบหน้าทั้งหมดใน session นี้หรือไม่?")) return;
  localStorage.removeItem(SESSION_KEY);
  session = { current: 1, responses: {} };
  if (cloudAuth.signedIn && cloudReady) cloudAuth.deleteSession().catch(console.warn);
  history.replaceState(null, "", "/");
  render();
  showToast("รีเซ็ตความคืบหน้าแล้ว");
});
const authButton = el("auth-button");
if (cloudAuth.configured) {
  authButton.classList.remove("hidden");
  authButton.textContent = cloudAuth.signedIn ? "ออกจากระบบ" : "เข้าสู่ระบบเพื่อ sync";
  authButton.title = cloudAuth.signedIn ? "ออกจากระบบบัญชีนี้" : "เข้าสู่ระบบเพื่อใช้ session ร่วมกันบนอุปกรณ์อื่น";
  authButton.addEventListener("click", () => cloudAuth.signedIn ? cloudAuth.signOut() : cloudAuth.signIn());
}
function showToast(message) {
  const toast = el("toast");
  toast.textContent = message;
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("show"), 2200);
}
document.addEventListener("keydown", (event) => {
  if (event.altKey && event.key === "ArrowRight" && session.current < questions.length) goTo(session.current + 1);
  if (event.altKey && event.key === "ArrowLeft" && session.current > 1) goTo(session.current - 1);
});
const viewButtons = [...document.querySelectorAll(".view-mode-btn")];
const syncViewButtons = () => viewButtons.forEach((btn) => btn.setAttribute("aria-checked", String(btn.dataset.mode === viewMode)));
viewButtons.forEach((btn) => btn.addEventListener("click", () => {
  viewMode = VIEW_MODES.includes(btn.dataset.mode) ? btn.dataset.mode : "answer";
  try { localStorage.setItem(VIEW_KEY, viewMode); } catch (_) {}
  syncViewButtons();
  hiddenPrior.clear();
  markEntry(session.current);
  render();
}));
syncViewButtons();
const menuToggle = document.getElementById("menu-toggle");
const topbarMenu = document.getElementById("topbar-menu");
const setMenuOpen = (open) => {
  topbarMenu.classList.toggle("is-open", open);
  menuToggle.setAttribute("aria-expanded", String(open));
};
menuToggle.addEventListener("click", (event) => {
  event.stopPropagation();
  setMenuOpen(!topbarMenu.classList.contains("is-open"));
});
document.addEventListener("click", (event) => {
  if (!topbarMenu.contains(event.target)) setMenuOpen(false);
});
markEntry(session.current);
render();
