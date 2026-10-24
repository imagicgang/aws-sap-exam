const SESSION_KEY = "sap-c02-practice-session-v1";
const response = await fetch("/data/questions.json");
if (!response.ok) throw new Error("โหลดคลังข้อสอบไม่สำเร็จ");
const questions = await response.json();
const byId = new Map(questions.map((q) => [q.id, q]));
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
let toastTimer;

const el = (id) => document.getElementById(id);
const grid = el("question-grid");
const optionContainer = el("options");
const reviewPanel = el("review-panel");
const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const fmt = (value) => escapeHtml(value).replace(/\n/g, "<br>");

function save() {
  localStorage.setItem(SESSION_KEY, JSON.stringify({ version: 1, current: session.current, responses: session.responses }));
  el("save-label").textContent = "บันทึกในเครื่องแล้ว";
}
function responseFor(id) { return session.responses[id] || { selected: [], submitted: false, correct: false }; }
function exactMatch(a, b) { return a.length === b.length && a.every((x) => b.includes(x)); }

function renderGrid() {
  const frag = document.createDocumentFragment();
  let answered = 0, correct = 0, wrong = 0;
  questions.forEach((q) => {
    const r = responseFor(q.id);
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `q-chip${q.id === session.current ? " current" : ""}${r.submitted ? (r.correct ? " correct" : " wrong") : ""}`;
    btn.textContent = q.id;
    btn.setAttribute("aria-label", `ข้อ ${q.id}${r.submitted ? r.correct ? " ตอบถูก" : " ตอบผิด" : r.selected.length ? " เลือกคำตอบแล้ว" : " ยังไม่ทำ"}`);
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
      <section class="review-section"><h3>Short Note</h3><p>${fmt(study.shortNoteTh)}</p></section>
      <section class="review-section"><h3>Overview</h3><p>${fmt(study.overviewTh)}</p>${study.overviewFlow?.length ? `<div class="overview-flow">${study.overviewFlow.map((item, index) => `${index ? '<span class="flow-arrow" aria-hidden="true">→</span>' : ""}<span class="flow-node">${escapeHtml(item)}</span>`).join("")}</div>` : ""}</section>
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
  const r = responseFor(q.id);
  const letters = q.options.map((o) => o.letter);
  el("question-position").textContent = `QUESTION ${q.id} OF ${questions.length}`;
  el("question-number").textContent = `QUESTION ${String(q.id).padStart(3, "0")}`;
  el("question-stem").textContent = q.stem;
  el("question-type").textContent = q.selectCount > 1 ? `เลือก ${q.selectCount} คำตอบ` : "เลือก 1 คำตอบ";
  el("select-hint").textContent = q.selectCount > 1 ? `เลือกให้ครบ ${q.selectCount} ข้อจึงจะส่งคำตอบได้` : "เลือกคำตอบที่ถูกต้องที่สุดหนึ่งข้อ";
  el("source-warning").textContent = q.sourceNote || "";
  el("source-warning").classList.toggle("hidden", !q.sourceNote);
  el("answered-badge").classList.toggle("hidden", !r.submitted);
  el("reset-question-button").classList.toggle("hidden", !r.selected.length);
  el("nav-current").textContent = q.id;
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
      const current = responseFor(q.id);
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
  el("selection-note").textContent = r.submitted ? "ส่งคำตอบแล้ว · คำตอบถูกไฮไลต์สีเขียว" : r.selected.length ? `เลือกแล้ว ${r.selected.length}${q.selectCount > 1 ? ` / ${q.selectCount}` : ""} คำตอบ` : "เลือกคำตอบเพื่อเริ่มทำข้อนี้";
  el("submit-button").disabled = r.submitted || r.selected.length !== q.selectCount;
  renderReview(q, r);
  renderGrid();
}

function goTo(id) {
  if (!validId(id)) return;
  session.current = id;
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
el("reset-button").addEventListener("click", () => {
  if (!confirm("ล้างคำตอบและความคืบหน้าทั้งหมดใน session นี้หรือไม่?")) return;
  localStorage.removeItem(SESSION_KEY);
  session = { current: 1, responses: {} };
  history.replaceState(null, "", "/");
  render();
  showToast("รีเซ็ตความคืบหน้าแล้ว");
});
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
render();
