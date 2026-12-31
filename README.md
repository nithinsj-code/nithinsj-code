<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=210&section=header&text=Nithin%20S%20J&fontSize=58&fontColor=ffffff&fontAlignY=38&desc=B.Tech%20AI%20%26%20Data%20Science%20%7C%20Full-Stack%20AI%20Builder&descAlignY=60&descSize=18" width="100%" alt="Nithin S J" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=19&pause=1100&color=2EA043&center=true&vCenter=true&width=520&lines=Solo+full-stack+AI+product+builder;Freelance+web+developer;Voice+AI+%C2%B7+LLM+apps+%C2%B7+Computer+vision" alt="Typing tagline" />

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-nithin--sj-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/nithin-sj)
[![Email](https://img.shields.io/badge/Email-sjnithincode%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:sjnithincode@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-nithinsj--code-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/nithinsj-code)

</div>

---

## About Me

I'm **Nithin S J**, a B.Tech **Artificial Intelligence and Data Science** student.

I build full-stack AI products solo—from idea and schema to deployment. I also take on freelance web development projects.

Most of my work focuses on LLM apps, voice interfaces, computer vision, and practical web tools.

---

## Tech Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,ts,js,html,css,nextjs,react,vite,tailwind&perline=9" alt="Languages and frontend stack" />

<br/>

<img src="https://skillicons.dev/icons?i=fastapi,flask,express,supabase,postgres,pytorch,tensorflow,vercel&perline=8" alt="Backend, data, ML, and hosting stack" />

<br/>

**Also in my repos:** Google Gemini · Groq · OpenAI SDK · Ollama · FAISS · Playwright · Three.js · Leaflet · Zustand · Zod · pytest · Render · Netlify · Kaggle

</div>

---

## How I Build

```mermaid
flowchart LR
    A[Problem] --> B[Plan & Schema]
    B --> C[UI<br/>Next.js / React + Vite]
    B --> D[API<br/>FastAPI / Next.js Routes]
    D --> E[AI Layer<br/>Gemini / Groq / Ollama]
    D --> F[(Supabase<br/>Auth + Postgres + RLS)]
    C --> G[Test & Verify]
    E --> G
    F --> G
    G --> H[Ship<br/>Vercel / Render]
```

**For ML research:** data audit → frozen patient-level split → locked analysis plan → training → validation checks → one-shot test → local demo.

---

## Featured Projects

### 1. [pediatric-wrist-fracture-two-view-prediction](https://github.com/nithinsj-code/pediatric-wrist-fracture-two-view-prediction)

> **Research use only — not for diagnosis.**

- **What it does:** Tests whether a DenseNet121 model that learns to fuse AP and lateral pediatric wrist X-rays outperforms a single view or simple score averaging on **GRAZPEDWRI-DX**.
- **Why it matters:** Reports a **negative result honestly**. On the locked test set (696 first-visit studies, 636 patients), learned fusion (`C`: 0.9757 AUROC) showed **no statistically supported improvement** over the lateral view alone (`A_lat`: 0.9759) or score averaging (`B_mean`: 0.9783, Brier 0.0431).
- **Stack:** `PyTorch` · `torchvision` · `FastAPI` · `Next.js` · `pytest` · `Kaggle`

---

### 2. [JustSpeak (ஒன்று பேசு)](https://github.com/nithinsj-code/JustSpeak) · [Live Demo](https://justspeak-z.vercel.app)

- **What it does:** Voice-first Tamil and English agent that guides elderly users through an old-age pension application with zero reading or typing.
- **Why it matters:** Removes form and literacy barriers by using speech extraction, mishear recovery, read-back confirmation, and a strict backend state machine.
- **Stack:** `Python` · `FastAPI` · `Google Gemini` · `gTTS` · `Playwright` · `Supabase` · `React` · `Vite` · `Tailwind CSS` · `Three.js` · `Framer Motion`

---

### 3. [Pitch2Scale](https://github.com/nithinsj-code/Pitch2Scale) · [Live Demo](https://pitch2scale.vercel.app)

- **What it does:** Turns a raw startup idea into a pitch deck outline, market analysis, speech script, AI coach feedback, and downloadable PDF/PPTX exports.
- **Why it matters:** Uses dual-LLM routing—Groq for fast generation and Gemini for deeper reasoning—so founders can go from rough idea to structured draft quickly.
- **Stack:** `Next.js 16` · `TypeScript` · `Tailwind CSS` · `Supabase` · `Groq` · `Google Gemini` · `Zustand` · `Zod` · `jsPDF` · `PptxGenJS`

---

### 4. [waitwise-ev](https://github.com/nithinsj-code/waitwise-ev) · [Live Demo](https://waitwise-ev.vercel.app)

- **What it does:** Estimates total EV charging time—travel + arrival wait + charging—across **2,631 Tamil Nadu stations** from the open EV Charge India dataset (plus 2 reference test stations).
- **Why it matters:** Helps riders compare reachable stations by total time instead of distance alone, and lets them log actual waits against estimates. **Wait times, occupancy, and queues are simulated estimates, not live data.**
- **Stack:** `Next.js 15` · `React 19` · `TypeScript` · `Tailwind CSS` · `Leaflet` · `OpenStreetMap` · `Lucide React`

---

### 5. [sadhurangam](https://github.com/nithinsj-code/sadhurangam) · [Live Demo](https://sadhurangam.vercel.app)

- **What it does:** Real-time multiplayer chess web app with a soft neumorphic interface and Tamil-themed identity.
- **Why it matters:** Pairs low-latency move sync via Supabase Realtime with Supabase Auth and Row Level Security in a responsive browser experience.
- **Stack:** `React` · `Vite` · `Supabase` · `chess.js` · `react-chessboard` · `Framer Motion` · `Lucide React`

---

## Other Projects

| Project | What it does | Primary Stack |
| --- | --- | --- |
| [draftrex](https://github.com/nithinsj-code/draftrex) | Multi-client voice matching that rewrites drafts in each client's style | Next.js, FastAPI, Supabase, Groq |
| [prep4future-ai](https://github.com/nithinsj-code/prep4future-ai) | Career platform with ATS resume scoring, mock interviews, and coaching | React, TypeScript, FastAPI, Groq |
| [doc-genius](https://github.com/nithinsj-code/doc-genius) | PDF Q&A and content generation using embeddings and vector search | FastAPI, Google Gemini, FAISS, JS |
| [crop-mate](https://github.com/nithinsj-code/crop-mate) | Smart farming app for crop recommendations, expenses, and schemes | React, Vite, Express, Gemini, Supabase |
| [naturo-crop](https://github.com/nithinsj-code/naturo-crop) | Plant disease detection and crop planning assistant | FastAPI, TensorFlow, Ollama, HTML |
| [SketchGPT](https://github.com/nithinsj-code/SketchGPT) | Web canvas app for creating drawings with AI integration | React, Flask, Google Gemini, Pillow |
| [xbridge](https://github.com/nithinsj-code/xbridge) | Browser extension to continue AI chats across platforms | JavaScript, Chrome Extension APIs |

---

## GitHub Activity

<div align="center">

<img src="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/stats.svg" width="100%" alt="GitHub activity stats: contributions, active days, longest streak, and current streak" />

<sub>Updated every 12 hours via GitHub Actions.</sub>

</div>

---

## Contribution Snake

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/snake.svg" />
  <img src="https://raw.githubusercontent.com/nithinsj-code/nithinsj-code/output/snake.svg" width="100%" alt="Contribution snake animation" />
</picture>

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2c5364,50:203a43,100:0f2027&height=110&section=footer" width="100%" alt="" />

**Open to internships and freelance work.** Reach out on [LinkedIn](https://www.linkedin.com/in/nithin-sj) or via [sjnithincode@gmail.com](mailto:sjnithincode@gmail.com).

</div>
