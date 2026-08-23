import json
import streamlit as st
from src.utils import validate_inputs
from src.resume_analyzer import analyze_resume

# 1. Page Configuration
st.set_page_config(
    page_title="AI Resume Critic | Tech-Roast",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern SaaS UI Aesthetics & Results Dashboard
st.markdown("""
    <style>
    /* Main layout & background styling */
    .main {
        padding-top: 1rem;
    }
    
    /* Hero section styling */
    .hero-container {
        text-align: center;
        padding: 2rem 1rem 1.5rem 1rem;
        background: linear-gradient(135deg, rgba(255,75,75,0.08) 0%, rgba(255,143,0,0.05) 100%);
        border-radius: 16px;
        border: 1px solid rgba(255,75,75,0.2);
        margin-bottom: 2rem;
    }
    .hero-title {
        font-size: 2.6rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
        background: linear-gradient(90deg, #FF4B4B, #FF8F00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .badge {
        display: inline-block;
        background: #FF4B4B;
        color: white;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 12px;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.8rem;
    }
    .hero-subtitle {
        font-size: 1.15rem;
        color: #B0B8C4;
        margin-bottom: 0.6rem;
    }
    .hero-disclaimer {
        font-size: 0.85rem;
        color: #8892B0;
        font-style: italic;
    }
    
    /* Section headers */
    .section-header {
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 0.8rem;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Results container & cards */
    .results-card {
        background-color: rgba(255, 255, 255, 0.02);
        border: 1px dashed rgba(255, 255, 255, 0.15);
        border-radius: 12px;
        padding: 2.5rem;
        text-align: center;
        margin-top: 1.5rem;
    }

    /* Keyword badge styling */
    .keyword-badge {
        display: inline-block;
        background: rgba(255, 75, 75, 0.15);
        color: #FF6B6B;
        border: 1px solid rgba(255, 75, 75, 0.3);
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        margin: 4px;
    }

    /* Tech roast callout box */
    .roast-box {
        background: linear-gradient(135deg, rgba(255, 75, 75, 0.12) 0%, rgba(255, 143, 0, 0.08) 100%);
        border-left: 5px solid #FF4B4B;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
        margin-bottom: 1.5rem;
        font-size: 1.05rem;
        line-height: 1.6;
        color: #F7FAFC;
    }

    /* Footer */
    .app-footer {
        text-align: center;
        padding: 2rem 0 1rem 0;
        color: #718096;
        font-size: 0.85rem;
        border-top: 1px solid rgba(255, 255, 255, 0.08);
        margin-top: 3rem;
    }
    </style>
""", unsafe_allow_html=True)

# Session State Initialization
if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""
if "job_description" not in st.session_state:
    st.session_state.job_description = ""
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "analysis_started" not in st.session_state:
    st.session_state.analysis_started = False

# Sidebar Setup
with st.sidebar:
    st.title("⚡ Tech-Roast")
    st.caption("AI-Powered Resume Analysis")
    
    st.markdown("---")
    st.subheader("📋 How It Works")
    st.markdown("""
    1. **Paste your resume** text in the left panel.
    2. **Paste the target job description** in the right panel.
    3. Click **🔥 ROAST MY RESUME** to submit.
    4. Get ruthless AI feedback!
    """)
    
    st.markdown("---")
    st.subheader("🚀 Features Included")
    st.markdown("""
    - 📈 **ATS Match Score**
    - 🔍 **Missing Keyword Detection**
    - ⚠️ **Weak Bullet Rewrites**
    - 💪 **Core Strengths Analysis**
    - 🛠️ **Actionable Improvements**
    - 🌶️ **Silicon Valley Tech Roast**
    """)

# Header Section
st.markdown("""
    <div class="hero-container">
        <span class="badge">TECH-ROAST</span>
        <div class="hero-title">🤖 AI Resume Critic</div>
        <div class="hero-subtitle">Get brutally honest feedback on your resume against your target job description.</div>
        <div class="hero-disclaimer">Powered by Gemini • Ruthless feedback, useful improvements.</div>
    </div>
""", unsafe_allow_html=True)

# Input Section with st.form()
with st.container():
    with st.form(key="roast_form", clear_on_submit=False):
        col1, col2 = st.columns(2, gap="large")
        
        with col1:
            st.markdown('<div class="section-header">📄 Your Resume</div>', unsafe_allow_html=True)
            resume_input = st.text_area(
                label="Paste your resume text",
                value=st.session_state.resume_text,
                placeholder="[Paste your complete resume text here...]\n\nExample:\nJane Doe | Senior Software Engineer\n- Developed scalable microservices using Python and AWS...\n- Improved API response time by 40%...",
                height=320,
                key="input_resume_key",
                help="Paste the plain text content of your resume."
            )
            
        with col2:
            st.markdown('<div class="section-header">🎯 Target Job Description</div>', unsafe_allow_html=True)
            job_input = st.text_area(
                label="Paste the job description",
                value=st.session_state.job_description,
                placeholder="[Paste the target job description text here...]\n\nExample:\nWe are looking for a Senior Software Engineer with 5+ years of experience in Python, AWS, Docker, and Microservices architecture...",
                height=320,
                key="input_job_key",
                help="Paste the full job posting requirements and description."
            )

        st.markdown("<br>", unsafe_allow_html=True)
        
        # Roast Button inside form
        submit_btn = st.form_submit_button(
            label="🔥 ROAST MY RESUME",
            type="primary",
            use_container_width=True
        )

# Form Submission Logic & Gemini Integration
if submit_btn:
    st.session_state.resume_text = resume_input
    st.session_state.job_description = job_input
    st.session_state.analysis_started = True

    if not validate_inputs(resume_input, job_input):
        st.warning("⚠️ Please provide both your resume text and the target job description before submitting.")
        st.session_state.analysis_result = None
    else:
        with st.spinner("🔥 Tech-Roast in progress... Gemini AI is analyzing your resume..."):
            result = analyze_resume(resume_input, job_input)
            st.session_state.analysis_result = result

# Results Dashboard Section
st.markdown("---")

result = st.session_state.analysis_result

if not st.session_state.analysis_started or result is None:
    st.markdown("### 📊 Your Tech-Roast Results")
    st.markdown("""
        <div class="results-card">
            <p style="color: #A0AEC0; font-size: 1.05rem; margin: 0;">Submit your resume and target job description to generate your Tech-Roast.</p>
        </div>
    """, unsafe_allow_html=True)
elif isinstance(result, dict) and result.get("error"):
    st.markdown("### 📊 Your Tech-Roast Results")
    st.error(f"⚠️ {result.get('message', 'An error occurred during AI analysis.')}")
else:
    # Header & Action Buttons
    header_col, action_col = st.columns([3, 1])
    
    with header_col:
        st.markdown("## 🔥 Your Tech-Roast Results")
        st.caption("Here's how a ruthless technical recruiter sees your resume.")
        
    with action_col:
        st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
        if st.button("🔄 Start New Analysis", use_container_width=True):
            st.session_state.analysis_result = None
            st.session_state.analysis_started = False
            st.session_state.resume_text = ""
            st.session_state.job_description = ""
            st.rerun()

    # Score Cards
    score_col1, score_col2 = st.columns(2)
    overall_score = result.get("overall_score", 0)
    ats_score = result.get("ats_score", 0)
    
    score_col1.metric(label="Overall Resume Score", value=f"{overall_score} / 100")
    score_col2.metric(label="ATS Match Score", value=f"{ats_score} / 100")

    st.markdown("<br>", unsafe_allow_html=True)

    # Tech Roast (Prominent Callout Section)
    tech_roast_text = result.get("tech_roast", "")
    if tech_roast_text:
        st.markdown("### 🔥 THE TECH-ROAST")
        st.markdown(f'<div class="roast-box">"{tech_roast_text}"</div>', unsafe_allow_html=True)

    # Recruiter Summary
    summary_text = result.get("summary", "")
    with st.expander("🎯 Recruiter Summary", expanded=True):
        if summary_text:
            st.write(summary_text)
        else:
            st.info("No recruiter summary provided.")

    # Strengths & Missing Keywords (2-column layout)
    col_str, col_kw = st.columns(2, gap="medium")

    with col_str:
        st.markdown("### 💪 What You're Doing Right")
        strengths = result.get("strengths", [])
        if strengths:
            for s in strengths:
                st.markdown(f"- ✅ {s}")
        else:
            st.info("No major strengths were identified.")

    with col_kw:
        st.markdown("### 🔑 Missing Keywords")
        missing_kws = result.get("missing_keywords", [])
        if missing_kws:
            kw_html = "".join([f'<span class="keyword-badge">{kw}</span>' for kw in missing_kws])
            st.markdown(kw_html, unsafe_allow_html=True)
        else:
            st.info("No major missing keywords were detected.")

    st.markdown("<br>", unsafe_allow_html=True)

    # Weak Bullet Points
    st.markdown("### ⚠️ Weak Bullet Points")
    weak_bullets = result.get("weak_bullets", [])
    
    if weak_bullets:
        for idx, item in enumerate(weak_bullets, 1):
            original = item.get("original", "")
            problem = item.get("problem", "")
            improved = item.get("improved", "")
            
            with st.expander(f"Weak Bullet #{idx}: {original[:60]}...", expanded=(idx == 1)):
                if original:
                    st.markdown(f"**Original Bullet:**\n> {original}")
                if problem:
                    st.markdown(f"**Why It's Weak:**\n> ❌ {problem}")
                if improved:
                    st.markdown(f"**Recruiter Rewrite:**\n> ✨ `{improved}`")
    else:
        st.info("No weak bullet points were identified.")

    st.markdown("<br>", unsafe_allow_html=True)

    # Critical Gaps & Actionable Improvements (2-column layout)
    gap_col, imp_col = st.columns(2, gap="medium")

    with gap_col:
        st.markdown("### 🚨 Critical Gaps")
        critical_gaps = result.get("critical_gaps", [])
        if critical_gaps:
            for gap in critical_gaps:
                st.markdown(f"- 🚨 {gap}")
        else:
            st.info("No critical gaps identified.")

    with imp_col:
        st.markdown("### 🛠 Actionable Improvements")
        improvements = result.get("actionable_improvements", [])
        if improvements:
            for idx, imp in enumerate(improvements, 1):
                st.markdown(f"{idx}. {imp}")
        else:
            st.info("No actionable improvements identified.")

    st.markdown("---")

    # Export Options
    st.markdown("### 📋 Copy / Export Results")
    export_col1, export_col2 = st.columns(2)
    
    # Formatted plain text export
    report_text = f"""==================================================
AI RESUME CRITIC - TECH-ROAST REPORT
==================================================

OVERALL RESUME SCORE: {overall_score}/100
ATS MATCH SCORE: {ats_score}/100

--------------------------------------------------
THE TECH-ROAST
--------------------------------------------------
{tech_roast_text}

--------------------------------------------------
RECRUITER SUMMARY
--------------------------------------------------
{summary_text}

--------------------------------------------------
WHAT YOU'RE DOING RIGHT
--------------------------------------------------
""" + "\n".join([f"- {s}" for s in result.get("strengths", [])]) + f"""

--------------------------------------------------
MISSING KEYWORDS
--------------------------------------------------
""" + ", ".join(result.get("missing_keywords", [])) + f"""

--------------------------------------------------
WEAK BULLET POINTS & REWRITES
--------------------------------------------------
""" + "\n\n".join([f"[{idx+1}] ORIGINAL: {b.get('original','')}\n    PROBLEM:  {b.get('problem','')}\n    REWRITE:  {b.get('improved','')}" for idx, b in enumerate(result.get("weak_bullets", []))]) + f"""

--------------------------------------------------
CRITICAL GAPS
--------------------------------------------------
""" + "\n".join([f"- {g}" for g in result.get("critical_gaps", [])]) + f"""

--------------------------------------------------
ACTIONABLE IMPROVEMENTS
--------------------------------------------------
""" + "\n".join([f"{idx+1}. {imp}" for idx, imp in enumerate(result.get("actionable_improvements", []))])

    with export_col1:
        st.download_button(
            label="📄 Download Report (.txt)",
            data=report_text,
            file_name="tech_roast_analysis_report.txt",
            mime="text/plain",
            use_container_width=True
        )

    with export_col2:
        st.download_button(
            label="📦 Download JSON Data (.json)",
            data=json.dumps(result, indent=2),
            file_name="tech_roast_analysis.json",
            mime="application/json",
            use_container_width=True
        )

# Footer
st.markdown("""
    <div class="app-footer">
        AI Resume Critic • Built with Python, Streamlit & Gemini
    </div>
""", unsafe_allow_html=True)
