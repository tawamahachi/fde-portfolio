# 🚀 Fast-Track FDE Study Plan (18 weeks · 2 hours/day)

Source roadmap: https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap
"Step X #n" means item n in that step's list in the roadmap README. Tick boxes as you go.

## What is an FDE? (the 8-year-old version)
A company builds a super-smart robot brain (AI). A customer says "we want it to help us!"
The **Forward Deployed Engineer** is the person who goes to the customer, finds out what they need,
builds the AI helper for them, proves it works, makes it safe and fast, and then puts it live.
**Half builder, half detective, half teacher.** (Yes, that's three halves. FDEs work hard.)

## How every day works (2 hours)
| Time | What you do |
|------|-------------|
| 0:00–0:10 | **Recall:** write 3 things you remember from yesterday (no peeking) |
| 0:10–0:50 | **Learn:** read/watch today's roadmap items. For each, write one line: *"It's like…"* |
| 0:50–1:50 | **Build:** work on this week's portfolio project (with me, your tutor) |
| 1:50–2:00 | **Log:** commit your code + add one line to `LEARNING_LOG.md` |

- **Saturday = Build Day** (all 2 hours on the project).
- **Sunday = Show Day:** 1 hour finish/polish, 1 hour write a short LinkedIn/blog post explaining what you built *like you're talking to a customer*. FDEs get hired for explaining, not just coding.
- **Stuck for more than 20 minutes?** Ask me. That's what I'm here for.

## What you need (Week 0)
- [ ] Python 3.12+, VS Code, Git, a GitHub account
- [ ] An LLM API key (Anthropic or OpenAI) with a few dollars of credit; Ollama (free, local) later
- [ ] A free Google Colab account (for fine-tuning in Week 12)
- [ ] One GitHub repo per project, each with a README that has: the problem, a screenshot/GIF, how to run it, results

---

## 🗺️ The 18-week map

| Week | Roadmap | You learn | You build (portfolio) |
|------|---------|-----------|----------------------|
| 0 | Step 0 | Python + Git basics, the 6 magic words | `hello-llm`: first API call |
| 1–2 | Step 1 | How machines learn | **P1** Spam detector |
| 3–4 | Steps 2–3 | How LLMs think, picking models | **P2** LLM X-ray playground |
| 5 | Step 4 | Talking to AI well | **P3** Support-ticket triager |
| 6–7 | Step 5 | RAG: AI reads your documents | **P4 ⭐** "Ask the Docs" RAG app |
| 8–9 | Steps 6–7 | Agents, tools, MCP | **P5 ⭐** Ops agent + MCP server |
| 10 | Steps 8–9 | Proving it works, keeping it safe | **P6** Eval + guardrails for P4/P5 |
| 11 | Step 10 | Making AI fast and cheap | **P7** Local vs cloud benchmark |
| 12 | Step 11 | Teaching a model new tricks | **P8** LoRA fine-tune |
| 13 | Step 12 | Putting it live | Deploy P4 (FastAPI + Docker + cloud) |
| 14–16 | Step 13 | Real customer use case | **P9 ⭐⭐ Capstone:** voice AI agent |
| 17 | Step 14 | Interviews | Portfolio site + mock interviews |

⭐ = the projects to put at the top of your CV.

---

## Week 0 — Setup & the 6 magic words
*Like learning the names of your tools before building a treehouse.*
- **Day 1:** Install everything. Watch Step 0 video. Learn: LLM, RAG, MCP, Agent, Fine-tuning, Quantization.
- **Day 2–4:** Python crash course (variables, lists, dicts, functions, loops, files, `pip`, virtual envs). *Skip if you already code.*
- **Day 5:** Git + GitHub: init, add, commit, push. Create `fde-portfolio` repo.
- **Day 6 (Build):** `hello-llm`: a script that asks an LLM a question and prints the answer. Read the API key from an env var (never commit keys!).
- **Day 7 (Show):** Post: "I'm starting my journey to become an FDE. Here's what the 6 words mean."

## Weeks 1–2 — AI & ML Essentials (Step 1)
*A machine learns like a kid with flashcards: see examples, guess, get corrected, guess better.*
- **W1 D1:** Step 1 #1–2 · **D2:** #3–4 · **D3:** #5–6 · **D4:** #7–8 · **D5:** #9–10
- **W2 D1:** #11–12 · **D2:** #13–14 · **D3:** #15–17 · **D4:** #18 · **D5:** #19
- **P1 — Spam Detector** (scikit-learn): load an SMS spam dataset → one-hot/TF-IDF features → train/val/test split → train → show confusion matrix, precision & recall.
  - Done when: README explains *why* precision matters more than accuracy for spam.

## Weeks 3–4 — How LLMs Work + Choosing Models (Steps 2–3)
*An LLM is a super-autocomplete. It chops words into Lego bricks (tokens) and guesses the next brick, one at a time.*
- **W3 D1:** Step 2 #1–3 · **D2:** #4–7 · **D3:** #8–10 · **D4:** #11–12 · **D5:** #13
- **W4 D1:** Step 2 #14–16 · **D2:** #17–19 · **D3:** #20–23 · **D4:** Step 3 #1–3 · **D5:** Step 3 #4–6
- **P2 — LLM X-ray** (Streamlit app): count tokens in text, slider for temperature/top-p and see answers change, stream tokens live, show logprobs, compare cosine similarity of two sentences using embeddings, send the same prompt to a small vs large model and compare cost/quality.
  - Done when: someone non-technical can play with it and "get" how LLMs work.

## Week 5 — Prompt & Context Engineering (Step 4)
*Prompting is like giving instructions to a very smart new intern: be clear, give examples, say what format you want.*
- **D1:** Step 4 #1–2 · **D2:** #3–4 · **D3:** #5–7 · **D4:** #8–9 · **D5:** #10
- **P3 — Support-Ticket Triager:** read a CSV of customer emails → output JSON (category, urgency, sentiment, draft reply). Use a system prompt, few-shot examples, prompt chaining (classify → draft), and prompt caching.
  - Done when: it's tested on 30+ tickets and README shows a before/after of prompt v1 vs v3.

## Weeks 6–7 — RAG on Customer Data (Step 5) ⭐
*RAG = open-book exam. Before answering, the AI looks up the right pages in the customer's books.*
- **W6 D1:** Step 5 #1–2 · **D2:** #3–5 · **D3:** #6–8 · **D4:** #9–10 · **D5:** #11–12
- **W7 D1:** #13–14 · **D2:** #15–16 · **D3:** #17–19 · **D4:** #20–22 · **D5:** #23–24
- **P4 — "Ask the Docs":** upload PDFs (e.g. a company's HR policies) → chunk → embed → vector DB (Chroma/pgvector) → answer with **citations**.
  - W6: basic version working. W7: add BM25 hybrid search, a reranker, contextual retrieval, semantic caching.
  - Done when: answers cite sources and README compares "basic vs upgraded" retrieval quality.

## Weeks 8–9 — Agents, Tools & MCP (Steps 6–7) ⭐
*An agent is an AI with hands: it thinks, uses a tool, looks at the result, and thinks again — in a loop.*
- **W8 D1:** Step 6 #1–2 · **D2:** #3–5 · **D3:** #6–8 · **D4:** #9–10 · **D5:** #11
- **W9 D1:** Step 6 #12–14 · **D2:** #15–18 · **D3:** #19–21 · **D4:** Step 7 #1–3 · **D5:** Step 7 #4–7
- **P5 — Ops Agent:** a ReAct agent for a fake online shop that can look up orders, check stock, issue refunds (with **human approval** before refunds!). W9: expose the tools as your own **MCP server**, rebuild the flow in LangGraph, and add a second "research" subagent.
  - Done when: a demo GIF shows the agent solving a multi-step customer request.

## Week 10 — Evaluation, Observability, Safety (Steps 8–9)
*Evals are the report card that proves to the customer the AI actually works. Guardrails are the seatbelts.*
- **D1:** Step 8 #1–2 · **D2:** #3–4 · **D3:** #5–6 · **D4:** Step 9 #1–2 · **D5:** Step 9 #3–5
- **P6 — Report Card:** a test set of 50 Q&A pairs for P4 + LLM-as-judge scoring (faithfulness, relevance) + tracing (Langfuse or similar) + a prompt-injection test suite with guardrails for P5.
  - Done when: one command prints a score table. This is what FDEs show customers.

## Week 11 — Latency & Cost (Step 10)
*Making AI answer faster and cheaper, like packing a lunchbox smartly so it fits.*
- **D1:** Step 10 #1–4 · **D2:** #5–7 · **D3:** #8–10 · **D4:** #11–14 · **D5:** #15–17
- **P7 — Benchmark:** run a small model locally with Ollama (quantized GGUF) vs a cloud API on the same 20 prompts. Measure time-to-first-token, tokens/sec, cost, and quality.
  - Done when: README has a chart and a "which would I recommend to a customer and why" section.

## Week 12 — Fine-Tuning (Step 11)
*Fine-tuning = sending the model to a short summer school to learn one special skill.*
- **D1:** Step 11 #1–2 · **D2:** #3–4 · **D3:** #5–6 · **D4:** #7 · **D5:** #8–9
- **P8 — LoRA fine-tune** (Google Colab, QLoRA) a small model to write in one company's support style. Compare to prompting alone using your P6 eval.
  - Done when: README answers "was fine-tuning worth it vs a better prompt?" honestly.

## Week 13 — System Design & Deployment (Step 12)
*Moving from "works on my laptop" to "works for 1,000 people at the customer's office".*
- **D1:** Step 12 #1–2 · **D2:** #3–4 · **D3:** #5–7 · **D4:** #8–10 · **D5:** skim the [AI System Design guide](https://github.com/amitshekhariitbhu/ai-system-design)
- **Build:** wrap P4 in a FastAPI API → Dockerfile → deploy (Render/Fly.io/Railway free tier) → put an LLM gateway in front (e.g. LiteLLM) for model fallback.
  - Done when: P4 has a public URL and an architecture diagram in its README.

## Weeks 14–16 — Capstone: Real-Time Voice AI Agent (Step 13) ⭐⭐
*Building a robot receptionist that answers the phone, understands you, and books your appointment.*
- **W14 (architecture & turn-taking):** Step 13 #1–17, ~3–4 per day.
  - Build: cascaded pipeline (speech-to-text → LLM → text-to-speech) in the browser over WebSocket/WebRTC, e.g. with Pipecat or LiveKit Agents.
- **W15 (latency & conversation):** #18–32.
  - Build: measure voice-to-voice latency, sentence chunking + streaming TTS, function calls to book a slot, confirm-and-correct for names/dates.
- **W16 (production):** #33–49.
  - Build: barge-in handling, a phone number (Twilio trial), simulated-caller tests, metrics + cost-per-minute table.
- **P9 — "Clinic Receptionist" voice agent.** Done when: a 2-minute demo video + README with latency budget, eval results, and cost per minute.

## Week 17 — Interview Prep (Step 14)
- **D1–2:** Portfolio site (one page linking P1–P9, best 3 at the top). Polish READMEs.
- **D3:** AI system design practice: "Design a RAG for a bank" / "Design a voice agent for a hospital" (out loud, 45 min).
- **D4:** Customer scenario role-play with me: I'm a confused customer, you discover the need and propose a solution.
- **D5:** Live coding with AI agents: build a small feature in 45 min while explaining your thinking.
- **D6–7:** Update CV + LinkedIn, start applying.

---

## Rules for going fast
1. **Build > read.** If you're behind, cut reading, never cut building.
2. **Explain it simply or you don't know it yet.** Every Sunday post is your proof.
3. **Commit every day,** even small. A green GitHub graph tells recruiters you show up.
4. **Don't copy-paste code you can't explain.** I'll give you the boring parts; you write the important decisions.
