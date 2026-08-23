# AI Resume Critic — Tech-Roast

## Technical Design Document

---

## 1. Project Overview

### 1.1 Problem Statement
Job seekers in technology fields frequently submit resumes that fail to pass Applicant Tracking Systems (ATS) or initial technical recruiter screenings. Candidates often lack objective insight into how closely their resume aligns with a specific job posting, which technical keywords are missing, or which resume bullet points lack measurable impact.

### 1.2 Purpose of Application
**AI Resume Critic — Tech-Roast** is an AI-powered web application built to provide immediate, recruiter-grade analysis of a candidate's resume relative to a specific job description. By leveraging Google's Gemini LLM through prompt engineering, the application evaluates technical alignment, highlights critical skill gaps, identifies weak resume bullets, and provides actionable rewrites with quantified placeholders.

### 1.3 User Inputs & AI Outputs
- **User Inputs**:
  1. Plain text representation of the candidate's Resume.
  2. Plain text of the Target Job Description.
- **AI Outputs**:
  - Overall Resume Score & ATS Match Score (0–100 metrics).
  - High-level recruiter summary & strengths breakdown.
  - Missing critical keywords & skill gaps.
  - Weak bullet point analysis paired with recruiter-style rewrites.
  - Step-by-step actionable recommendations.
  - A direct, witty "Tech-Roast" callout highlighting core resume shortcomings.

---

## 2. System Goals

The system is designed around the following technical and functional goals:

1. **Direct Alignment Comparison**: Evaluate the candidate's resume explicitly against the target job posting requirements rather than providing generic feedback.
2. **Missing Keyword Extraction**: Isolate high-priority technical terms, frameworks, and qualifications present in the job posting but missing from the resume.
3. **Bullet Point Impact Analysis**: Detect low-impact or vague bullet points and generate metric-driven rewrites incorporating explicit placeholders (e.g., `[X%]`, `[N users]`).
4. **Recruiter Persona Simulation**: Deliver brutally honest, constructively critical feedback modeled after a senior Silicon Valley hiring manager ("Tech-Roast").
5. **Structured & Resilient Data Output**: Require the AI engine to return strict JSON data to enable structured UI rendering, robust validation, and clean data exports.

---

## 3. System Architecture

The overall system architecture is built around a decoupled modular pattern in Python:

- **Streamlit Web UI (`app.py`)**: Renders the frontend interface, handles form submission, applies custom CSS styling, and manages session state.
- **Form / Input Layer (`st.form`)**: Batches user inputs (resume and job description) to prevent premature API calls during text editing.
- **Session State Layer (`st.session_state`)**: Persists input values and analysis results across Streamlit re-render cycles.
- **Prompt Builder (`src/prompts.py`)**: Constructs the system persona and prompt payload instructing Gemini to evaluate inputs and output structured JSON.
- **Gemini Client Initialization (`src/gemini_client.py`)**: Manages environment variable loading via `python-dotenv` and initializes the modern `google-genai` Client SDK securely.
- **Resume Analyzer (`src/resume_analyzer.py`)**: Orchestrates the API execution (`gemini-2.5-flash`), invokes input validation, and manages JSON parsing.
- **Utility & Validation Layer (`src/utils.py`)**: Implements input checks, JSON code-fence cleaning, and top-level JSON key schema validation.
- **Results Dashboard**: Displays metrics, expandable bullet breakdowns, keyword badges, and plain text/JSON download options.

---

## 4. Data Flow

```
User Input (Resume + Job Description)
               ↓
     Streamlit Form (`st.form`)
               ↓
    Validation (`src/utils.validate_inputs`)
               ↓
  Prompt Builder (`src/prompts.build_resume_critic_prompt`)
               ↓
  Gemini Client (`src/gemini_client.get_gemini_client`)
               ↓
  Google Gemini API (`client.models.generate_content`)
               ↓
      Raw Response (JSON String)
               ↓
 JSON Cleaning (`src/utils.clean_json_response`)
               ↓
   JSON Parsing (`json.loads`)
               ↓
 Schema Validation (`src/utils.validate_json_structure`)
               ↓
 Session State (`st.session_state.analysis_result`)
               ↓
      Results Dashboard Rendering
```

---

## 5. Component Responsibilities

| Component File | Primary Responsibility |
| :--- | :--- |
| `app.py` | Renders the Streamlit frontend layout, applies CSS design system, handles user form inputs, manages session state lifecycle, and displays score metrics, roast callouts, expandable bullet rewrites, and report download buttons. |
| `src/gemini_client.py` | Responsible for reading `GEMINI_API_KEY` from `.env` using `python-dotenv` and instantiating the official `google.genai.Client` SDK. Throws explicit errors if key is missing or set to placeholder. |
| `src/prompts.py` | Contains `SYSTEM_PERSONA` instructions defining the "Tech-Roast" recruiter persona and anti-hallucination rules. Provides `build_resume_critic_prompt()` to embed resume and job description text into a strict JSON template. |
| `src/resume_analyzer.py` | Core orchestration logic (`analyze_resume()`). Executes input validation, retrieves Gemini client instance, calls model `gemini-2.5-flash` with `response_mime_type="application/json"`, cleans response text, parses JSON, and handles exceptions. |
| `src/utils.py` | Contains pure helper functions: `validate_inputs()` for non-empty checks, `clean_text()` for whitespace normalization, `clean_json_response()` for stripping Markdown code blocks, and `validate_json_structure()` for schema compliance. |

---

## 6. Gemini Integration Strategy

### 6.1 Authentication & Client Setup
- The application loads the API key from `.env` using `python-dotenv`.
- Client creation is handled by `get_gemini_client()`, which instantiates `genai.Client(api_key=api_key)` using the modern `google-genai` SDK.
- If `GEMINI_API_KEY` is undefined or set to a placeholder, a clear `ValueError` is raised.

### 6.2 Execution Configuration
- The system requests structured output by passing `config={"response_mime_type": "application/json"}` to `client.models.generate_content()`.
- The target model utilized is `gemini-2.5-flash`, providing fast response generation and structured JSON formatting.

### 6.3 Security Guarantee
- API keys are never exposed in prompt strings, client logs, UI components, or git repositories.

---

## 7. Prompt Engineering Strategy

The prompt logic in `src/prompts.py` relies on persona-based system instructions combined with strict JSON schema definitions:

### 7.1 Recruiter Persona Definition
Gemini is instructed to operate as **Tech-Roast**, a ruthless Silicon Valley technical recruiter and senior hiring manager who provides brutally honest, precise, and constructive feedback.

### 7.2 Core Instructions & Rules
1. **Target Comparison**: Analyze resume content directly against requirements found in the target job description.
2. **Anti-Hallucination Guardrails**:
   - Do NOT invent candidate experience, skills, or metrics not explicitly present in the resume.
   - Do NOT assume unstated technologies or provide false hiring guarantees.
3. **Explicit Quantified Placeholders**: For improved bullet points, Gemini is required to use explicit placeholders like `[X%]` or `[N users]` to signal where the candidate must provide actual numbers.
4. **Structured JSON Output**: Standardizes the output structure to ensure strict compliance with UI component rendering.

---

## 8. Data Validation

The validation pipeline enforces strict schema integrity before rendering results to the user:

1. **Input Validation (`validate_inputs`)**: Ensures both resume and job description text fields are non-empty and non-whitespace strings prior to making API calls.
2. **Code Block Strip (`clean_json_response`)**: Uses regular expressions (`re.sub`) to remove surrounding Markdown code fences (e.g. ```json ... ```) if returned by the LLM.
3. **JSON Decoding (`json.loads`)**: Converts cleaned string to a Python dictionary, catching `JSONDecodeError` exceptions gracefully.
4. **Schema Key Validation (`validate_json_structure`)**: Verifies the presence of all 9 required top-level keys:
   - `overall_score`, `ats_score`, `summary`, `strengths`, `missing_keywords`, `weak_bullets`, `critical_gaps`, `actionable_improvements`, `tech_roast`.

---

## 9. Session State Strategy

Streamlit executes the script top-to-bottom on every user interaction. To ensure data persistence and a seamless user experience, `st.session_state` stores key application states:

- `st.session_state.resume_text`: Preserves user's entered resume text.
- `st.session_state.job_description`: Preserves user's entered job description.
- `st.session_state.analysis_result`: Holds the parsed JSON result dictionary or error object.
- `st.session_state.analysis_started`: Tracks whether an analysis execution has been initiated.

**Benefits**: Prevents data loss during widget interactions, allows instant data rendering, and enables a clean reset via the "🔄 Start New Analysis" action.

---

## 10. Security

- **Environment Isolation**: The API key is stored strictly in `.env` (`GEMINI_API_KEY=...`).
- **Version Control Guard**: `.env` and `.venv/` are listed in `.gitignore` to prevent secret leakage to version control.
- **Sanitized Errors**: Exception handlers return generic, user-friendly messages in the UI without exposing API keys, client tracebacks, or system paths.

---

## 11. Error Handling

The application gracefully intercepts potential runtime failures:

| Scenario | Handling Strategy | User Experience |
| :--- | :--- | :--- |
| **Missing API Key** | Caught during `get_gemini_client()` invocation. | Renders an error message prompting user to check `.env` configuration. |
| **Empty Form Fields** | Caught by `validate_inputs()` upon form submission. | Displays warning banner requesting both inputs. |
| **API Network / Connection Error** | Caught by `try...except Exception` block in `resume_analyzer.py`. | Displays "Something went wrong while contacting Gemini. Please try again." |
| **Malformed JSON Output** | Caught by `json.JSONDecodeError` catch block. | Displays "Failed to parse structured JSON from Gemini response. Please try again." |
| **Missing JSON Schema Keys** | Caught by `validate_json_structure()` check. | Displays "Gemini response structure was missing expected analysis fields. Please try again." |

---

## 12. Deployment Architecture

### 12.1 Target Deployment Model (Pending Deployment)

```
User Browser
     ↓  (HTTPS)
Streamlit Cloud (Hosting Infrastructure)
     ↓
Streamlit Application Container (Python Runtime)
     ↓  (Encrypted API Requests)
Google Gemini API (Generative AI Endpoint)
```

*Note: Application deployment is currently pending. The local development environment is fully operational.*

---

## 13. Future Improvements

*(Proposed future ideas — not currently implemented in current release)*

- 📄 **Document File Parsing**: Integrate `PyPDF2` / `python-docx` for direct PDF and DOCX file uploads.
- 🔄 **Multi-Job Target Evaluation**: Compare a single resume against multiple job descriptions simultaneously.
- 📊 **Advanced Metric Radar Charts**: Visual skill match charts using Plotly or Streamlit native charting tools.
- 📑 **Exportable PDF Summary**: Direct generation of downloadable PDF evaluation reports.
- 💾 **Historical Analysis Log**: Save past resume analyses in SQLite/Local storage for progress tracking over time.
