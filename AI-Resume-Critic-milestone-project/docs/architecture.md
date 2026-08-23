# AI Resume Critic — System Architecture

This document provides a detailed visual overview of the application architecture, data flow, and module relationships for **AI Resume Critic — Tech-Roast**.

---

## 🏗️ Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Client_Layer ["Client & User Interface"]
        User([👤 User / Candidate])
        UI["🖥️ Streamlit UI (app.py)"]
        Form["📝 st.form ('roast_form')"]
    end

    subgraph Input_Processing ["Input Processing & Validation"]
        ValInputs{"utils.validate_inputs()"}
        WarnMsg["⚠️ Warning: Missing Inputs"]
    end

    subgraph Core_Orchestration ["Core Analysis & AI Orchestration"]
        Analyzer["resume_analyzer.analyze_resume()"]
        PromptBuilder["prompts.build_resume_critic_prompt()"]
        ClientInit["gemini_client.get_gemini_client()"]
    end

    subgraph External_Services ["External AI Service"]
        GeminiSDK["google-genai SDK"]
        GeminiAPI["🤖 Google Gemini API (gemini-2.5-flash)"]
    end

    subgraph Data_Validation ["Response Parsing & Validation"]
        CleanJSON["utils.clean_json_response()"]
        ParseJSON["json.loads()"]
        ValStructure{"utils.validate_json_structure()"}
    end

    subgraph State_Presentation ["State & Dashboard Presentation"]
        SState["💾 st.session_state (analysis_result)"]
        Dashboard["📊 Results Dashboard (app.py)"]
        Export["📄 Report Download (.txt / .json)"]
    end

    %% Flow Connections
    User -->|Enters Resume & Target JD| UI
    UI -->|Click 'ROAST MY RESUME'| Form
    Form --> ValInputs
    
    ValInputs -->|Invalid| WarnMsg
    ValInputs -->|Valid| Analyzer
    
    Analyzer --> PromptBuilder
    Analyzer --> ClientInit
    
    ClientInit -->|Loads GEMINI_API_KEY from .env| GeminiSDK
    PromptBuilder -->|System Persona + JSON Schema Prompt| GeminiSDK
    
    GeminiSDK -->|API Request| GeminiAPI
    GeminiAPI -->|Structured JSON Response| CleanJSON
    
    CleanJSON --> ParseJSON
    ParseJSON --> ValStructure
    
    ValStructure -->|Valid JSON Data| SState
    SState --> Dashboard
    Dashboard --> Export
```

---

## 📦 Source Code Modules & Responsibilities

| Module | Location | Role in Architecture |
| :--- | :--- | :--- |
| **`app.py`** | Root | Streamlit UI layout, custom CSS, input forms, state persistence, metric rendering, and report exports. |
| **`src/prompts.py`** | `src/` | Defines `SYSTEM_PERSONA` and builds prompt payload enforcing strict output JSON schema. |
| **`src/gemini_client.py`** | `src/` | Securely initializes `google.genai.Client` using environment variable `GEMINI_API_KEY`. |
| **`src/resume_analyzer.py`** | `src/` | Orchestrates prompt building, client API request, response cleaning, parsing, and error handling. |
| **`src/utils.py`** | `src/` | Provides pure validation functions (`validate_inputs`, `clean_json_response`, `validate_json_structure`). |

---

## 🔒 Security & Data Flow Summary

1. **Authentication**: `gemini_client.py` reads `GEMINI_API_KEY` from `.env` loaded via `python-dotenv`.
2. **Request Isolation**: All interaction with Gemini happens server-side within `resume_analyzer.py`.
3. **Structured Response**: Gemini is configured with `response_mime_type="application/json"` to guarantee machine-readable output.
4. **Validation Guard**: Unstructured or incomplete JSON responses are caught prior to updating session state.
