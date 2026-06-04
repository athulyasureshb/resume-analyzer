import streamlit as st
from helper import extract_text, get_skills, get_score

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Sidebar
st.sidebar.title("📄 Resume Analyzer")
st.sidebar.markdown("---")
st.sidebar.write("**How it works:**")
st.sidebar.write("1. Upload Resume PDF")
st.sidebar.write("2. Paste Job Description")
st.sidebar.write("3. Click Analyze")
st.sidebar.write("4. Get your Score!")
st.sidebar.markdown("---")
st.sidebar.write("**Supported PDFs:**")
st.sidebar.success("✅ Microsoft Word PDF")
st.sidebar.success("✅ Google Docs PDF")
st.sidebar.error("❌ Scanned/Photo PDF")

# Main title
st.title("🎯 Smart Resume Analyzer")
st.write("Find out how well your resume matches the job!")
st.markdown("---")

# PDF instructions
st.info("ℹ️ Only upload PDF created from Microsoft Word or Google Docs!")

col1, col2, col3 = st.columns(3)
with col1:
    st.success("✅ **Microsoft Word**\nFile → Save As → PDF")
with col2:
    st.success("✅ **Google Docs**\nFile → Download → PDF")
with col3:
    st.error("❌ **Not Supported**\nPhoto/Scanned PDF")

st.markdown("---")

# Two columns for input
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")
    pdf = st.file_uploader(
        "Choose PDF file",
        type="pdf",
        help="Only Word or Google Docs PDF works!"
    )

    if pdf is not None:
        with st.spinner("Reading PDF..."):
            resume_text = extract_text(pdf)

        if resume_text == "" or len(resume_text) < 20:
            st.error("❌ Could not read this PDF!")
            st.warning("Please use Word or Google Docs PDF!")
            pdf = None
        else:
            st.success("✅ Resume read successfully!")
            with st.expander("👁 See extracted text"):
                st.write(resume_text[:500])

with col2:
    st.subheader("📋 Job Description")
    job = st.text_area(
        "Paste job description here",
        height=300,
        placeholder="""Paste job description here...

Example:
Looking for Python developer
Requirements: Python, SQL, Flask
Good communication skills"""
    )

st.markdown("---")

# Analyze button
if st.button("🔍 Analyze Now", use_container_width=True):

    if pdf is None:
        st.error("❌ Please upload a valid resume PDF!")

    elif job == "":
        st.error("❌ Please paste job description!")

    else:
        with st.spinner("Analyzing your resume..."):
            score = get_score(resume_text, job)
            matched, missing = get_skills(resume_text, job)

        st.markdown("---")
        st.subheader("📊 Results")

        # Metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Match Score", f"{score}%")
        col2.metric("Matched Skills", len(matched))
        col3.metric("Missing Skills", len(missing))

        # Progress bar
        st.write("**Match Score:**")
        st.progress(score)

        # Feedback
        if score >= 75:
            st.success("✅ Excellent! Great match! Apply now!")
        elif score >= 50:
            st.warning("⚠️ Good match but needs improvement!")
        else:
            st.error("❌ Poor match! Update your resume!")

        st.markdown("---")

        # Skills columns
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Skills")
            if matched:
                for skill in sorted(matched):
                    st.success(f"✅ {skill}")
            else:
                st.warning("No skills matched!")

        with col2:
            st.subheader("❌ Missing Skills")
            if missing:
                for skill in sorted(missing):
                    st.error(f"❌ {skill}")
            else:
                st.success("🎉 No missing skills!")

        st.markdown("---")

        # Download report
        report = f"""
RESUME ANALYSIS REPORT
======================
Match Score: {score}%

MATCHED SKILLS:
{chr(10).join(sorted(matched)) if matched else "None"}

MISSING SKILLS:
{chr(10).join(sorted(missing)) if missing else "None"}

SUGGESTION:
{"Great match! Apply now!" if score >= 75
 else "Add missing skills to improve resume!"}
        """

        st.download_button(
            label="⬇ Download Report",
            data=report,
            file_name="resume_report.txt"
        )