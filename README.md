<a href="https://aminebayar.dev"><img src="assets/banner.svg" width="100%" alt="Mohamed Amine Bayar, AI Engineer: LLM agents, retrieval, vision-language models and evaluation." /></a>

<p align="center">
  <a href="https://aminebayar.dev"><img src="https://img.shields.io/badge/Portfolio-aminebayar.dev-ef3b2d?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=0b0d12" alt="Portfolio: aminebayar.dev" /></a>
  <a href="https://linkedin.com/in/amine-bayar"><img src="https://img.shields.io/badge/LinkedIn-amine--bayar-0b0d12?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:mohamedamine.bayar@outlook.com"><img src="https://img.shields.io/badge/Email-Contact%20me-0b0d12?style=for-the-badge&logo=microsoftoutlook&logoColor=white" alt="Email" /></a>
  <img src="https://img.shields.io/badge/Open%20to-6--month%20PFE%20internship%20%C2%B7%20Feb%202027-ffd400?style=for-the-badge&labelColor=0b0d12" alt="Open to a 6-month PFE internship from February 2027" />
</p>

## 👋 About me

I'm an AI Engineering student at **ESPRIT** (Tunisia) who likes building AI systems end to end:
from data and retrieval, through LLM agents, to an API, a UI and a CI pipeline that checks the numbers.

- 🧠 I build **multi-agent LLM systems** with LangGraph and **RAG pipelines** with LangChain, FAISS and pgvector.
- 👁️ I fine-tune small open **vision-language models** with **LoRA** on cheap cloud GPUs and check the gain on public benchmarks.
- 📏 I care about **evaluation first**: a measured baseline, then every improvement shown as a delta.
- 🏥 Recent focus: **AI for healthcare and accessibility**: emergency-department patient routing, clinical trial matching,
  and charts made readable for blind people.
- 🎯 Looking for a **6-month end-of-studies (PFE) internship in AI engineering, from February 2027**.

## 🚀 Featured projects

### 🚑 [ED Flow](https://github.com/MohamedAmineBayar1/ed-flow)

A discrete-event simulation of an emergency department in which **LangGraph** agents route patients
by FRENCH triage level and adjust staffing live, compared with fixed rules on the same simulated patients.

- A patient graph with a weighted priority score over the 6 FRENCH triage levels, plus a supervisor agent that opens triage posts,
  starts team triage and moves patients between units, with every decision checked by guardrails.
- Paired benchmark over **15 scenarios × 30 seeds** with 95% confidence intervals. On a normal day: average wait **−16%**,
  time to triage **−49%**, critical patients seen on time **70% → 86%**; under overload the wait falls by 32–86%.
- FastAPI + WebSocket backend and a React control room where staff accept or reject the agents' suggestions live.

`Python` `LangGraph` `SimPy` `FastAPI` `React`

### ♿ [Charts for Blind Readers](https://github.com/MohamedAmineBayar1/charts-for-blind-readers) · [model on Hugging Face](https://huggingface.co/frozen0/qwen3vl-2b-chartqa-lora)

Give it a PDF: it finds each chart, extracts the data behind it as a table with a small
vision-language model, writes a spoken-style summary and saves a report built for screen readers.

- Chart detection with PyMuPDF (embedded images and vector drawings), then **Qwen3-VL-2B** for the table and the summary.
- **LoRA fine-tuning** (PEFT) on 24k ChartQA training examples for about **$5** of cloud GPU (Modal).
- Measured against a zero-shot baseline on ChartQA test: chart-to-table RMS-F1 **64.8 → 89.5** (+24.7, 95% CI +20.2 to +29.1);
  question answering unchanged (79.3 → 79.9, not significant), reported as such.
- Accessible HTML reports (real tables with headers, one heading per chart) plus a plain-text version.

`Python` `PyTorch` `Hugging Face Transformers` `PEFT/LoRA` `PyMuPDF` `Modal` `pytest`

### 🩺 [Clinical Trial Matcher](https://github.com/MohamedAmineBayar1/clinical-trial-matcher)

Matches a synthetic patient description to ClinicalTrials.gov trials, then judges every
inclusion/exclusion criterion as `met` / `not_met` / `unknown` with an evidence quote checked verbatim.

- BM25 and pgvector retrieval with hard age/sex/status filters over **8,930 trials**, then a **LangGraph** agent per trial.
- Evaluated on the **TREC 2021 Clinical Trials** benchmark: filters raised nDCG@10 from **0.511 → 0.532**;
  **79%** trial-level agreement with expert labels over 120 trials and 3,024 criteria.
- Provider-agnostic LLM layer, versioned prompts with disk caching, FastAPI + Streamlit, Docker, and an evaluation gate in CI.

`Python` `LangGraph` `PostgreSQL/pgvector` `BM25` `FastAPI` `Streamlit` `Docker` `GitHub Actions`

### 🎬 [Footage Finder](https://github.com/MohamedAmineBayar1/footage-finder)

A local script-to-timeline editor: it finds stock footage for each line of narration (Pixabay,
Wikimedia Commons, Internet Archive), builds captions and renders a YouTube-ready MP4.
Uses an LLM through any OpenAI-compatible API.

`Python` `FFmpeg` `LLMs` `OpenAI-compatible APIs`

### 📺 [Episodle](https://github.com/MohamedAmineBayar1/episodle) · [play it live](https://episodle.me)

A daily TV-show guessing game: everyone gets the same mystery episode and has six guesses to
name the show from its screenshots.

`TypeScript` `Next.js` `React` `Tailwind CSS` `TMDb API` `Cloudflare Pages`

## 💼 Experience

| Role | Where | When | Highlights |
| --- | --- | --- | --- |
| AI Engineering Summer Intern | ESPRIT | 2026 | LangGraph multi-agent system routing ED patients; −16% simulated wait, −49% time to triage over 15 scenarios |
| AI Immersion Intern | ESPRIT | 2025 | CNN defect classifier (92% accuracy), SHAP/Grad-CAM explanations, RAG assistant over Eurocode |
| Odoo Developer Intern | WeDo Consult | 2023 | Maintenance management system in Odoo ERP for 30 users |

## 🛠️ Tech stack

**AI / LLM**<br/>
<img src="https://img.shields.io/badge/LangGraph-12151c?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph" />
<img src="https://img.shields.io/badge/LangChain-12151c?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" />
<img src="https://img.shields.io/badge/PyTorch-12151c?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" />
<img src="https://img.shields.io/badge/Hugging%20Face-12151c?style=flat-square&logo=huggingface&logoColor=white" alt="Hugging Face" />
<img src="https://img.shields.io/badge/LoRA%20%2F%20PEFT-12151c?style=flat-square" alt="LoRA / PEFT" />
<img src="https://img.shields.io/badge/TensorFlow-12151c?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow" />
<img src="https://img.shields.io/badge/scikit--learn-12151c?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
<img src="https://img.shields.io/badge/FAISS-12151c?style=flat-square&logo=meta&logoColor=white" alt="FAISS" />
<img src="https://img.shields.io/badge/pgvector-12151c?style=flat-square&logo=postgresql&logoColor=white" alt="pgvector" />
<img src="https://img.shields.io/badge/Streamlit-12151c?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />

**Languages & backend**<br/>
<img src="https://img.shields.io/badge/Python-12151c?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/TypeScript-12151c?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
<img src="https://img.shields.io/badge/Java-12151c?style=flat-square&logo=openjdk&logoColor=white" alt="Java" />
<img src="https://img.shields.io/badge/SQL-12151c?style=flat-square&logo=postgresql&logoColor=white" alt="SQL" />
<img src="https://img.shields.io/badge/FastAPI-12151c?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
<img src="https://img.shields.io/badge/React-12151c?style=flat-square&logo=react&logoColor=white" alt="React" />
<img src="https://img.shields.io/badge/Spring%20Boot-12151c?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot" />
<img src="https://img.shields.io/badge/Next.js-12151c?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js" />

**Data & MLOps**<br/>
<img src="https://img.shields.io/badge/PostgreSQL-12151c?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
<img src="https://img.shields.io/badge/MongoDB-12151c?style=flat-square&logo=mongodb&logoColor=white" alt="MongoDB" />
<img src="https://img.shields.io/badge/Docker-12151c?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
<img src="https://img.shields.io/badge/MLflow-12151c?style=flat-square&logo=mlflow&logoColor=white" alt="MLflow" />
<img src="https://img.shields.io/badge/Airflow-12151c?style=flat-square&logo=apacheairflow&logoColor=white" alt="Airflow" />
<img src="https://img.shields.io/badge/GitHub%20Actions-12151c?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />

## 🌍 Languages

Arabic (native) · English (bilingual) · French (working proficiency)

<img src="assets/footer.svg" width="100%" alt="" />
