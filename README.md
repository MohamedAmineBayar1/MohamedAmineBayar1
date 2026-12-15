<img src="https://capsule-render.vercel.app/api?type=waving&color=1F3864&height=160&section=header&text=Mohamed%20Amine%20Bayar&fontSize=40&fontColor=ffffff&fontAlignY=38&desc=AI%20Engineering%20Student%20%C2%B7%20LLM%20Agents%20%C2%B7%20Retrieval%20%C2%B7%20Evaluation&descAlignY=60&descSize=16" width="100%" alt="Mohamed Amine Bayar, AI Engineering Student" />

<p align="center">
  <a href="https://aminebayar.dev"><img src="https://img.shields.io/badge/Portfolio-aminebayar.dev-1F3864?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio: aminebayar.dev" /></a>
  <a href="https://linkedin.com/in/amine-bayar"><img src="https://img.shields.io/badge/LinkedIn-amine--bayar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:mohamedamine.bayar@outlook.com"><img src="https://img.shields.io/badge/Email-Contact%20me-1F3864?style=for-the-badge&logo=microsoftoutlook&logoColor=white" alt="Email" /></a>
  <img src="https://img.shields.io/badge/Open%20to-Final--year%20AI%20internship-2E7D32?style=for-the-badge" alt="Open to a final-year AI internship" />
</p>

## 👋 About me

I'm an AI Engineering student at **ESPRIT** (Tunisia) who likes building AI systems end to end:
from data and retrieval, through LLM agents, to an API, a UI and a CI pipeline that checks the numbers.

- 🧠 I build **multi-agent LLM systems** with LangGraph and **RAG pipelines** with LangChain, FAISS and pgvector.
- 📏 I care about **evaluation first**: a measured baseline, then every improvement shown as a delta.
- 🏥 Recent focus: **AI for healthcare**, including emergency-department patient routing and clinical trial matching.
- 🎯 Looking for a **final-year internship in AI engineering**.

## 🚀 Featured projects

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
| AI Engineering Summer Intern | ESPRIT | 2026 | LangGraph multi-agent system re-routing ED patient pathways; −20% simulated wait time |
| AI Immersion Intern | ESPRIT | 2025 | CNN defect classifier (92% accuracy), SHAP/Grad-CAM explanations, RAG assistant over Eurocode |
| Odoo Developer Intern | WeDo Consult | 2023 | Maintenance management system in Odoo ERP for 30 users |

## 🛠️ Tech stack

**AI / LLM**<br/>
<img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph" />
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" />
<img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow" />
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
<img src="https://img.shields.io/badge/FAISS-0467DF?style=flat-square&logo=meta&logoColor=white" alt="FAISS" />
<img src="https://img.shields.io/badge/pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="pgvector" />
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />

**Languages & backend**<br/>
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
<img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java" />
<img src="https://img.shields.io/badge/SQL-336791?style=flat-square&logo=postgresql&logoColor=white" alt="SQL" />
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
<img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot" />
<img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js" />

**Data & MLOps**<br/>
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
<img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white" alt="MongoDB" />
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
<img src="https://img.shields.io/badge/MLflow-0194E2?style=flat-square&logo=mlflow&logoColor=white" alt="MLflow" />
<img src="https://img.shields.io/badge/Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white" alt="Airflow" />
<img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />

## 🌍 Languages

Arabic (native) · English (bilingual) · French (working proficiency)

<img src="https://capsule-render.vercel.app/api?type=waving&color=1F3864&height=90&section=footer" width="100%" alt="" />
