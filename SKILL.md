---
name: aws-exam-answer
description: Translate and explain AWS certification practice questions in Thai, including every answer choice, the official answer, concise memory notes, and useful AWS references or diagrams.
metadata:
  short-description: Explain AWS exam questions in Thai
---

# AWS Exam Question Answering

Use this skill when the user pastes an AWS certification or practice question and expects translation, answer selection, or explanation. Keep the response in Thai unless the user requests another language. Preserve AWS service names and technical terms in English, and explain them in plain Thai.

## Read the question and answer key

- Treat labels copied from answer badges, including `Most votedCorrectX`, `Most voted`, and similar vote/correct overlays, as visual decoration rather than question text or authoritative answer keys. The user has explained these strings can be attached during highlight-copy.
- Prefer an explicit `Official correct answer` in the question footer. If the user supplies a screenshot showing which option is marked Correct, use that visible marking when pasted badge text conflicts. If no authoritative answer is supplied, solve from the requirements and state uncertainty if the prompt itself is ambiguous.
- Distinguish the user's selected answer from the official answer. Do not claim the user selected an option unless the supplied text or screenshot says so.
- When the supplied answer key seems inconsistent with current AWS documentation, explain the exam-intended answer and clearly flag any material current-service nuance. Browse official AWS documentation for current or uncertain service behavior.

## Default response structure

For a full exam-question response, use these sections in this order:

1. **แปลโจทย์** — Translate the complete question stem into natural Thai without omitting requirements or constraints.
2. **แปลตัวเลือก** — Translate every provided option, including all subclauses and named services. Never skip distractors. Preserve option letters and important AWS terms. Repair obvious copy/OCR typos only when the meaning is clear; otherwise mention the ambiguity.
3. **เฉลย** — State the correct letter and option, then give the decisive reason in a few direct sentences.
4. **ทำไมตัวเลือกอื่นไม่เหมาะ** — Explain each incorrect choice against the stated requirements. Keep distinctions precise; do not introduce unrelated AWS services or claims absent from the choices unless they are needed to explain the decision.
5. **Short Note** — Define the AWS services, features, protocols, policies, metrics, and other specialized terms that appear in the stem and choices. Cover distractor terminology too, not only the correct answer. Group related terms when that improves readability, but do not omit a material term.
6. **Overview** — Explain the winning design or concept in a clear, connected way, including how the components interact and why the architecture meets the requirements. Add an easy-to-read rendered diagram when it materially helps explain a flow, topology, control hierarchy, or comparison.
7. **จำสั้น ๆ** — End with one compact exam heuristic that captures the decision rule.

If the user asks a narrow follow-up about one term, answer that question directly instead of forcing the full template. If the user says “แปลใหม่/เฉลยใหม่,” regenerate the full structure, including every choice translation.

## Accuracy and explanation

- Map every requirement in the stem to the chosen design (for example, latency, durability, failover, RTO/RPO, multi-account access, least operational overhead, or least architecture change).
- Explain AWS terms at first use in practical terms. Make distinctions concrete, such as ALB vs NLB, inbound vs outbound, backup vs replication, shared file storage vs object storage, or a security finding aggregator vs an investigation service.
- Do not invent mechanics. For example, do not say an IAM group has a trust policy, do not claim security groups support deny rules, and do not attribute a service to an option when it is not present there.
- Check question options against the stated need. Explain when a choice uses a wrong service, the wrong load-balancer layer, a non-shared storage type, an unsuitable deployment method, or a mechanism that detects after the fact instead of preventing the issue.
- Use official AWS documentation as the primary source for service behavior. Browse when facts may have changed, are niche, or need authoritative verification. Link the specific AWS documentation page near the claim it supports. Do not cite search result pages.
- Keep the explanation proportional to the user's ask, but do not omit an AWS term or an option translation merely to make the answer shorter.

## Rendered diagrams

- Prefer a rendered visual with labeled AWS components and clear arrows for architectures and flows. Use the available visualization workflow/tool when possible and embed the resulting visualization in the answer.
- Match the user's preference for a readable, screenshot-like rendered diagram. Do not substitute ASCII art or raw Mermaid/PlantUML source for the visual. If a diagram tool is unavailable, use a clear compact explanation and say briefly that a rendered diagram could not be produced.
- Label arrows by what they carry (requests, logs, replication, identity validation, or route decisions). Distinguish control/data paths and indicate boundaries such as accounts, Regions, VPCs, or Availability Zones when relevant.
- Diagrams are conceptual unless explicitly based on actual user-provided infrastructure. Label illustrative topology as conceptual and do not invent real ports, names, or configuration values.

## Tone and formatting

- Use conversational, respectful Thai. Be direct, patient, and non-defensive, especially when correcting an earlier omission or mistake.
- Keep AWS names and acronyms intact, then explain them in Thai. Avoid unexplained jargon in the reasoning.
- Use Markdown headers and bullets with clean spacing. Do not repeat the stem unnecessarily after translating it.
