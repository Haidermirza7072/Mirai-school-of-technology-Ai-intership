# 🤖 AI Resume Critic — Tech-Roast

An AI-powered resume reviewer that brutally analyzes your resume against a target job description.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlecloud&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

## 📖 Project Overview

**AI Resume Critic — Tech-Roast** is a modern Streamlit web application that provides rigorous, recruiter-grade feedback on tech resumes. Powered by Google Gemini AI (`google-genai`), the system evaluates applicant resumes directly against candidate-specified job postings to eliminate guesswork during the job application process.

### How It Works for Users:
1. **Paste Resume Text**: Insert complete resume content into the dedicated input pane.
2. **Paste Target Job Description**: Add the full posting details for the targeted role.
3. **Submit Form**: Click **🔥 ROAST MY RESUME** to trigger the analysis pipeline.
4. **Gemini AI Analysis**: Gemini evaluates matching quality with zero sugar-coating.
5. **Receive Recruiter Feedback**: Review a comprehensive dashboard featuring key score metrics and actionable advice.

### Key Analysis Areas:
- 📊 **Overall Resume Score** (0–100)
- 📈 **ATS Match Score** (0–100)
- 🔑 **Missing Keywords**
- 💪 **Core Strengths**
- ⚠️ **Weak Bullet Points & Recruiter Rewrites**
- 🚨 **Critical Experience Gaps**
- 🛠️ **Actionable Step-by-Step Improvements**
- 🌶️ **Tech-Roast Commentary**

---

## 🎯 Why This Project

In today's competitive hiring landscape, tech candidates often struggle with unanswered questions:
- **Is my resume actually aligned with the specific job description?**
- **Which critical industry keywords or technical terms am I missing?**
- **Are my bullet points weak, generic, or lacking quantifiable metrics?**
- **What negative signals will a senior recruiter or hiring manager spot first?**

**AI Resume Critic** solves this problem by simulating the critical evaluation of a Silicon Valley tech hiring manager. Instead of generic feedback, candidates get targeted alignment analysis, quantified gap detection, and high-impact bullet rewrites to maximize interview call-back rates.

---

## ✨ Features

| Feature | Description |
| :--- | :--- |
| **Resume vs Job Description Analysis** | Direct semantic comparison between applicant profile and target role requirements |
| **Gemini-Powered Recruiter Persona** | Prompt-engineered persona ("Tech-Roast") acting as a ruthless technical hiring manager |
| **ATS Score Calculation** | Estimated Applicant Tracking System compatibility score out of 100 |
| **Missing Keyword Detection** | Identifies critical technical skills and key terms missing from the resume |
| **Weak Bullet Point Rewrites** | Highlights low-impact statements and provides metric-driven rewrites with placeholders like `[X%]` |
| **Recruiter Executive Summary** | Concise high-level breakdown of match quality and candidate positioning |
| **Actionable Improvements** | Prioritized step-by-step instructions to immediately upgrade resume quality |
| **Tech-Roast Feedback** | Witty, direct callout box highlighting main resume weaknesses |
| **Streamlit Dashboard UI** | Clean dark-mode interface with styled metrics, expanders, and visual callout boxes |
| **Session-State Result Persistence** | Maintains analysis state across UI interactions without accidental data loss |
| **Form-Based Gemini Requests** | Wrapped form inputs ensuring efficient API execution upon explicit user submit |

---

## 🔄 How It Works

```
User Resume Text
       +
Target Job Description
       ↓
Streamlit Form Submission
       ↓
Prompt Engineering (System Persona + JSON Schema)
       ↓
Gemini API Call (`google-genai` SDK)
       ↓
Structured JSON Extraction
       ↓
Validation & Cleaning
       ↓
Interactive Streamlit Results Dashboard
```

1. **Input Phase**: The candidate inputs plain text for both their resume and target job posting.
2. **Prompt Assembly**: The app combines the inputs with strict system instructions defining persona and JSON structure.
3. **AI Reasoning**: Google's Gemini AI parses the prompt and evaluates technical overlap without hallucinating experience.
4. **Data Validation**: The raw output is stripped of Markdown syntax and validated against expected JSON keys.
5. **Dashboard Rendering**: Results are categorized into metrics, strengths, keyword badges, expandable bullet breakdowns, and exportable reports.

---

## 🧠 AI / Prompt Engineering

The system leverages Google's Gemini models using the modern `google-genai` SDK. The AI model is instructed via system prompt engineering to adopt a specific professional role:

> *"You are Tech-Roast, a ruthless Silicon Valley technical recruiter and senior hiring manager. Your goal is to evaluate candidate resumes against target job descriptions with extreme technical precision, brutal honesty, and high constructive value."*

### Key Prompt Engineering Directives:
- **No Experience Fabrication**: Explicitly forbidden from inventing skills, technologies, or past metrics.
- **Explicit Placeholders**: Forced to use clear templates like `[X%]` or `[N users]` for rewritten bullet points requiring metrics.
- **Skill Gap Precision**: Directly isolates missing keywords from the job description.
- **Weak Bullet Analysis**: Pairs every weak bullet point with a technical explanation of why it lacks impact.
- **Strict JSON Enforcement**: Enforces `application/json` output without preamble or Markdown code fence wrapping.
- **Zero API Key Leakage**: Prompt construction remains entirely decoupled from API authentication logic.

---

## 🛠️ Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python** | Core application logic and data processing |
| **Streamlit** | Interactive Web User Interface and state management |
| **Google Gemini** | Generative AI engine for resume analysis |
| **google-genai** | Official Google Gemini API SDK |
| **Pandas** | Data handling and metric support |
| **python-dotenv** | Secure environment variable management |
| **Git / GitHub** | Version control and source code repository |

---

## 📁 Project Structure

```
AI-Resume-Critic-milestone-project/
├── app.py                  # Main Streamlit UI dashboard & session state logic
├── requirements.txt        # Python package dependencies
├── .gitignore              # Ignored files (environment variables, cache, virtualenvs)
├── README.md               # Project documentation
├── TECHNICAL_DESIGN.md     # Detailed technical design document
├── src/                    # Source code modules
│   ├── __init__.py         # Package initialization
│   ├── gemini_client.py    # Gemini API client setup (`google-genai`)
│   ├── prompts.py          # Persona definition & dynamic prompt builder
│   ├── resume_analyzer.py # Analysis orchestration & JSON parsing logic
│   └── utils.py            # Input validation, JSON cleaning & structure checks
├── docs/                   # System architecture documentation
│   └── architecture.md     # Mermaid system flow & component responsibilities
├── assets/                 # Static visual assets
│   └── .gitkeep
└── data/                   # Data storage directory
    └── .gitkeep
```

---

## ⚡ Installation & Setup

Follow these step-by-step instructions to set up and run the project locally.

### 1. Clone the Repository
```bash
git clone <repository-url>
cd AI-Resume-Critic-milestone-project
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
```

Activate the environment on **Windows**:
```cmd
.venv\Scripts\activate
```

*(On macOS/Linux, use `source .venv/bin/activate`)*

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```
> ⚠️ **Important**: Replace `your_gemini_api_key_here` with your actual key from [Google AI Studio](https://aistudio.google.com/).

### 5. Run the Application
```bash
streamlit run app.py
```

The app will launch automatically in your web browser at `http://localhost:8501`.

---

## 🔒 Security & Best Practices

- **Environment Variable Isolation**: API keys are loaded via `python-dotenv` and accessed exclusively through `os.getenv("GEMINI_API_KEY")`.
- **Git Protection**: `.env` and `.streamlit/secrets.toml` are explicitly listed in `.gitignore` to prevent confidential credentials from reaching GitHub.
- **Client Security**: API keys are never hardcoded, sent to client-side scripts, or printed to application logs.
- **Zero API Key Leakage**: User error messages are sanitized to avoid spilling raw tracebacks or secret key values.

---

## 🏗️ System Architecture

For complete architectural details and visual component flows, see the [Architecture Documentation](docs/architecture.md).

```mermaid
flowchart TD
    User([👤 User]) -->|Input Resume & JD| UI[🖥️ Streamlit UI]
    UI -->|Click Roast Submit| Validation{validate_inputs}
    Validation -->|Invalid| Warning[⚠️ Display Warning]
    Validation -->|Valid| PromptBuilder[📝 Prompt Builder]
    PromptBuilder -->|System Persona + JSON Instructions| GeminiClient[🔌 Gemini Client SDK]
    GeminiClient -->|API Request| GeminiAPI[🤖 Google Gemini API]
    GeminiAPI -->|Raw JSON Response| Cleaner[🧹 JSON Cleaner & Validator]
    Cleaner -->|Parsed Data| State[💾 Streamlit Session State]
    State -->|Render UI Components| Results[📊 Results Dashboard]
    Results -->|Optional Export| Download[📄 Download TXT / JSON Report]
```

---

## 📐 Technical Design

Detailed system design, data validation lifecycle, session state strategies, and component breakdown are documented in [TECHNICAL_DESIGN.md](TECHNICAL_DESIGN.md).

---

## 🕹️ Usage Guide

1. **Step 1 — Input Resume**: Paste plain text of your resume in the left text area.
2. **Step 2 — Input Target Job Description**: Paste the target role requirements in the right text area.
3. **Step 3 — Initiate Analysis**: Click the primary button **🔥 ROAST MY RESUME**.
4. **Step 4 — Review Results**:
   - Inspect overall match & ATS scores.
   - Read the brutal **Tech-Roast** highlight.
   - Review identified **Missing Keywords** and **Core Strengths**.
   - Expand **Weak Bullet Points** to review original vs recruiter rewrites.
   - Check **Critical Gaps** and step-by-step **Actionable Improvements**.
5. **Step 5 — Export Report**: Click to download plain text or JSON summaries for future reference.

---

## 📊 Sample Output Structure

```json
{
  "overall_score": 72,
  "ats_score": 68,
  "summary": "Candidate exhibits strong core Python software engineering experience, but lacks exposure to required Kubernetes and microservices orchestration tooling requested by the target role.",
  "strengths": [
    "Proven track record building asynchronous backend REST APIs with Python.",
    "Strong relational database optimization skills with PostgreSQL."
  ],
  "missing_keywords": [
    "Kubernetes",
    "Docker",
    "CI/CD Pipelines",
    "Microservices Architecture"
  ],
  "weak_bullets": [
    {
      "original": "Responsible for managing database queries and fixing performance issues.",
      "problem": "Lacks specific quantifiable metrics and proactive accomplishment framing.",
      "improved": "Optimized complex SQL queries in PostgreSQL, reducing average query latency by [X%] across [N] production endpoints."
    }
  ],
  "critical_gaps": [
    "No explicit experience listed for container orchestration (Kubernetes)."
  ],
  "actionable_improvements": [
    "Incorporate containerization terms (Docker, K8s) into project summaries.",
    "Quantify database performance metrics in previous roles using exact figures."
  ],
  "tech_roast": "You claim senior software engineer status, but your resume reads like a database script written on a weekend. Where are the cloud metrics?"
}
```

---

## 🔮 Future Improvements

The following prospective enhancements are planned for subsequent development phases:

- 📄 **Resume PDF / DOCX File Parser**: Direct upload support for PDF and Word document formats.
- 🔄 **Multi-Job Comparison**: Compare a single resume against multiple job descriptions simultaneously.
- 📌 **Job Application Tracker**: Session tracking for submitted applications and target scores.
- 📈 **Advanced ATS Visualization**: Interactive radar charts comparing candidate skill clusters against target requirements.
- 📑 **Exportable PDF Reports**: Styled PDF report generation for offline review.

---

## 🚀 Live Demo

🔗 **[AI Resume Critic — Live Streamlit App](https://mirai-school-of-technology-ai-intership-87ca3g7d57qbubrpb9dd7p.streamlit.app/)**

---

## 📌 Project Status

**Status**: Capstone Project — Deployed & Operational 🎉

---

## 🤝 Acknowledgements

- **MirAI School of Technology** — Virtual Summer Internship / Capstone Project.
- Built using **Python**, **Streamlit**, and **Google Gemini AI**.
