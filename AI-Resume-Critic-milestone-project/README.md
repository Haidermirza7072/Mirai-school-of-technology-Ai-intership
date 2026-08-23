# 🔥 AI Resume Critic (Tech-Roast)

An AI-powered application that acts as a ruthless Silicon Valley recruiter, analyzing your resume against target job descriptions to reveal missing keywords, weak bullet points, and actionable improvements.

---

## 🛠️ Tech Stack

- **Language:** Python
- **Frontend Framework:** Streamlit
- **AI Model SDK:** `google-genai` (Google Gemini API)
- **Environment Management:** `python-dotenv`
- **Data Handling:** Pandas
- **Version Control:** Git & GitHub

---

## 📌 Current Project Status

`Phase 1 - Foundation`

---

## 🚀 Planned Features

- **Phase 1:** Project foundation, clean folder structure, minimal dependencies, and security setup.
- **Phase 2:** Resume & Job Description input interface in Streamlit.
- **Phase 3:** Integration with Google Gemini API using modern `google-genai` SDK and recruiter prompt engineering.
- **Phase 4:** Keyword extraction, weak bullet point identifier, and improvement feedback scoring.
- **Phase 5:** UI enhancements and production readiness.

---

## ⚙️ Basic Local Setup Instructions

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd AI-Resume-Critic-milestone-project
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variable**
   Open `.env` and set your Gemini API key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

4. **Run the Streamlit Application**
   ```bash
   streamlit run app.py
   ```

---

## 🔒 Security Note

> **CRITICAL:** The `.env` file containing your `GEMINI_API_KEY` must **never** be committed to GitHub or shared publicly. Ensure `.env` remains in `.gitignore`.
