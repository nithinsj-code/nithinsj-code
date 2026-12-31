<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img alt="Nithin S J — Full-stack AI product builder" src="./assets/banner-dark.svg" width="100%">
</picture>

I'm Nithin S J, a B.Tech Artificial Intelligence and Data Science student building full-stack AI
products solo — from database schema and model logic to deployed UI. I also take on freelance web
development work. Most of what I ship sits between voice AI, LLM workflows, and applied computer
vision.

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/capabilities-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/capabilities-light.svg">
  <img alt="Capability map across five areas tied to real repositories" src="./assets/capabilities-dark.svg" width="100%">
</picture>

---

### What I build

**LLM apps and agents** — structured pipelines that route between providers, validate outputs, and
stay responsive under load. In
[Pitch2Scale's router](https://github.com/nithinsj-code/Pitch2Scale/blob/main/lib/ai/router.ts),
requests use Groq for fast streaming and Gemini Flash or Pro for depth, with latency and routing
logged to Supabase. In
[DraftRex's voice analyzer](https://github.com/nithinsj-code/draftrex/blob/main/apps/api/app/services/voice_analyzer.py),
client writing samples are distilled into schema-validated JSON profiles tailored to each account.

**Voice AI** — interfaces built for people who shouldn't have to read or type through a web form.
[JustSpeak](https://github.com/nithinsj-code/JustSpeak) replaces an old-age pension form with a
Tamil/English voice loop driven by a strict
[state machine](https://github.com/nithinsj-code/JustSpeak/blob/main/backend/services/state_machine.py)
and a
[session router](https://github.com/nithinsj-code/JustSpeak/blob/main/backend/routers/session.py)
with bilingual intent detection, read-back confirmation, mid-flow slot updates, and an optional skip
after three turns.

**Computer vision** — disciplined evaluation before architecture hype. For
[pediatric-wrist-fracture-two-view-prediction](https://github.com/nithinsj-code/pediatric-wrist-fracture-two-view-prediction),
I compared a single-view DenseNet121 against a shared-encoder two-view fusion model in
[`src/models.py`](https://github.com/nithinsj-code/pediatric-wrist-fracture-two-view-prediction/blob/main/src/models.py),
then wrapped the checkpoint in an in-memory FastAPI + Next.js Grad-CAM demo in
[`demo/backend/main.py`](https://github.com/nithinsj-code/pediatric-wrist-fracture-two-view-prediction/blob/main/demo/backend/main.py).
*Research use only, not for diagnosis.*

**Full-stack web** — interactive tools built end to end with Next.js, React, TypeScript, and
Supabase. [WaitWise EV's calculation module](https://github.com/nithinsj-code/waitwise-ev/blob/main/src/lib/calculations.ts)
models safe reach, road distance, and FIFO port queues across 2,631 Tamil Nadu charging stations
(*wait times and queues are simulated estimates, not live data*). In
[Sadhurangam](https://github.com/nithinsj-code/sadhurangam/blob/main/src/hooks/useChessGame.jsx),
move history is replayed with `chess.js` and synchronized over Supabase Realtime.

**Backend and data** — FastAPI services, Postgres schemas with Row Level Security, and local vector
retrieval. [DocGenius](https://github.com/nithinsj-code/doc-genius/blob/main/backend/main.py) pairs
PDF extraction with FAISS similarity search and Gemini embeddings, while
[Pitch2Scale's schema](https://github.com/nithinsj-code/Pitch2Scale/blob/main/supabase/schema.sql)
isolates per-user projects and usage logs behind RLS policies.

---

### Selected work

| | |
|---|---|
| **[pediatric-wrist-fracture-two-view-prediction](https://github.com/nithinsj-code/pediatric-wrist-fracture-two-view-prediction)** | Two-view (AP + lateral) DenseNet121 study on GRAZPEDWRI-DX with patient-level splits, calibration, and Grad-CAM. Reports a negative result honestly: on 696 locked first-visit test studies (636 patients), learned fusion (`0.9757` AUROC) showed no statistically supported gain over lateral alone (`0.9759`) or score averaging (`0.9783`). **Research use only, not for diagnosis.** |
| **[JustSpeak](https://github.com/nithinsj-code/JustSpeak)** | Voice-first Tamil/English agent for old-age pension applications. Zero reading or typing required, with mishear retries, read-back confirmation, and Playwright automation against a mock portal. [Live demo](https://justspeak-z.vercel.app). |
| **[Pitch2Scale](https://github.com/nithinsj-code/Pitch2Scale)** | Dual-LLM workspace that turns a startup idea into a pitch deck outline, market breakdown, speech script, and coach feedback, with PDF and PPTX export. [Live demo](https://pitch2scale.vercel.app). |
| **[WaitWise EV](https://github.com/nithinsj-code/waitwise-ev)** | Compares EV charging stations by travel + wait + charging time across 2,631 Tamil Nadu locations from the open EV Charge India dataset. **All wait times, occupancy, and queues are simulated estimates, not live data.** [Live demo](https://waitwise-ev.vercel.app). |
| **[Sadhurangam](https://github.com/nithinsj-code/sadhurangam)** | Real-time multiplayer chess with a neumorphic UI, move replay via `chess.js`, and Supabase Auth, Realtime, and RLS. [Live demo](https://sadhurangam.vercel.app). |

More repositories — including [draftrex](https://github.com/nithinsj-code/draftrex),
[prep4future-ai](https://github.com/nithinsj-code/prep4future-ai),
[doc-genius](https://github.com/nithinsj-code/doc-genius),
[crop-mate](https://github.com/nithinsj-code/crop-mate),
[naturo-crop](https://github.com/nithinsj-code/naturo-crop),
[SketchGPT](https://github.com/nithinsj-code/SketchGPT), and
[xbridge](https://github.com/nithinsj-code/xbridge) — live on
[GitHub](https://github.com/nithinsj-code?tab=repositories).

---

### What building these taught me

**Strong baselines make every experiment clearer.** In the pediatric wrist fracture study,
benchmarking learned two-view fusion directly against single-view DenseNet121 and score averaging
on locked patient-level splits produced a clean, reproducible finding.

**Natural speech works best with calm, guided turns.** Designing JustSpeak around a bilingual state
machine—with read-back confirmation, mid-flow updates, and voice-only navigation—makes complex
forms genuinely accessible.

**Right-sizing the model unlocks better product UX.** Routing Pitch2Scale between Groq for speed
and Gemini for depth lets each deliverable feel fast while keeping structured outputs consistent.
DraftRex applies the same idea with per-client JSON voice profiles.

**Transparency is a feature.** WaitWise EV pairs real Tamil Nadu station coordinates with clear
labels for simulated queues, and the wrist fracture demo pairs Grad-CAM visuals with an explicit
research-only notice.

---

### How JustSpeak runs

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pipeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/pipeline-light.svg">
  <img alt="JustSpeak state machine showing greeting, intent capture, slot filling with a three-retry mishear loop, confirmation with repeat or correct branch, submit, and done" src="./assets/pipeline-dark.svg" width="100%">
</picture>

Audio moves through a strict state machine in Tamil or English. Unclear turns loop back into
`SLOT_FILLING` up to three times before offering a skip, and confirmation lets the caller repeat or
correct a value before saving to Supabase.

---

### Working with

`Python` · `TypeScript` · `JavaScript` · `Next.js` · `React` · `Vite` · `Tailwind CSS` · `FastAPI` · `Flask` · `Express` · `Supabase` · `PostgreSQL` · `PyTorch` · `TensorFlow` · `Google Gemini` · `Groq` · `Ollama` · `FAISS` · `Playwright` · `Three.js` · `Leaflet` · `Zustand` · `Zod` · `pytest` · `Vercel` · `Render`

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/stats.svg">
  <img alt="GitHub activity stats: contributions, active days, longest streak, and current streak" src="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/stats.svg" width="100%">
</picture>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/snake.svg">
  <img alt="Contribution graph rendered as a snake" src="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/snake.svg" width="100%">
</picture>

---

[LinkedIn](https://www.linkedin.com/in/nithin-sj) · [sjnithincode@gmail.com](mailto:sjnithincode@gmail.com)
