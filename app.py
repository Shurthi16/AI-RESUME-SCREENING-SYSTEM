import streamlit as st
import os
import pandas as pd
from resume_parser import extract_text_from_pdf, extract_skills
from matcher import calculate_relevance
from utils import get_resume_files, read_job_description

# Page configuration
st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📄",
    layout="wide"
)

# Title and description
st.title("🤖 AI Resume Screening System")
st.markdown("Upload resumes and a job description to automatically rank candidates by relevance")

# Create folders if they don't exist
os.makedirs("resumes", exist_ok=True)

# Sidebar for job description
st.sidebar.header("📝 Job Description")
job_desc_option = st.sidebar.radio(
    "Source",
    ["Use sample job description", "Upload job description (.txt)"]
)

if job_desc_option == "Upload job description (.txt)":
    uploaded_jd = st.sidebar.file_uploader("Upload job description", type=["txt"])
    if uploaded_jd:
        job_description = uploaded_jd.read().decode("utf-8")
        st.sidebar.success("Job description uploaded!")
    else:
        job_description = read_job_description("sample_job.txt")
        st.sidebar.info("Using sample job description")
else:
    job_description = read_job_description("sample_job.txt")
    st.sidebar.text_area("Job Description Preview", job_description[:300] + "...", height=200)

# Main section: Resume upload
st.header("📤 Upload Resumes")
uploaded_resumes = st.file_uploader(
    "Upload PDF resumes (multiple allowed)",
    type=["pdf"],
    accept_multiple_files=True
)

# Save uploaded resumes
if uploaded_resumes:
    for resume in uploaded_resumes:
        with open(os.path.join("resumes", resume.name), "wb") as f:
            f.write(resume.getbuffer())
    st.success(f"Saved {len(uploaded_resumes)} resume(s) to 'resumes' folder")

# Get all resumes from folder
resume_files = get_resume_files("resumes")

if not resume_files:
    st.info("📁 No resumes found. Please upload PDF resumes to get started.")
    st.stop()

# Process resumes when button clicked
if st.button("🔍 Screen Resumes", type="primary"):
    with st.spinner("Analyzing resumes... This may take a minute"):
        results = []
        
        for resume_path in resume_files:
            filename = os.path.basename(resume_path)
            
            # Extract text
            resume_text = extract_text_from_pdf(resume_path)
            
            if not resume_text:
                st.warning(f"Could not extract text from {filename}")
                continue
            
            # Calculate relevance
            relevance_score, keywords = calculate_relevance(resume_text, job_description)
            
            # Extract skills
            skills = extract_skills(resume_text)
            
            # Store results
            results.append({
                "Filename": filename,
                "Relevance Score": relevance_score,
                "Matching Keywords": ", ".join(keywords[:5]),
                "Skills Found": ", ".join(skills[:8]) if skills else "None detected",
                "Resume Text": resume_text[:500] + "..."  # Preview
            })
        
        # Create DataFrame and sort by relevance
        df = pd.DataFrame(results)
        df = df.sort_values("Relevance Score", ascending=False).reset_index(drop=True)
        df.index = df.index + 1  # Start numbering from 1
        
        # Display results
        st.header("🏆 Screening Results")
        
        # Summary metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Resumes", len(df))
        col2.metric("Top Score", f"{df['Relevance Score'].max():.1f}%")
        col3.metric("Average Score", f"{df['Relevance Score'].mean():.1f}%")
        
        # Results table
        st.dataframe(
            df[["Filename", "Relevance Score", "Matching Keywords", "Skills Found"]],
            use_container_width=True,
            column_config={
                "Relevance Score": st.column_config.ProgressColumn(
                    "Relevance Score",
                    format="%.1f%%",
                    min_value=0,
                    max_value=100,
                ),
            }
        )
        
        # Detailed view for top candidate
        st.subheader("📄 Top Candidate Details")
        top_candidate = df.iloc[0]
        st.markdown(f"**Resume:** {top_candidate['Filename']}")
        st.markdown(f"**Relevance Score:** {top_candidate['Relevance Score']}%")
        st.markdown(f"**Key Matching Terms:** {top_candidate['Matching Keywords']}")
        st.markdown(f"**Skills Detected:** {top_candidate['Skills Found']}")
        st.markdown("**Resume Preview:**")
        st.text(top_candidate['Resume Text'])
        
        # Download button
        csv = df.to_csv(index=False)
        st.download_button(
            "📥 Download Results (CSV)",
            csv,
            "screening_results.csv",
            "text/csv",
            key='download-csv'
        )

# Instructions section
with st.expander("ℹ️ How to Use This Tool"):
    st.markdown("""
    1. **Upload resumes**: Click "Browse files" to upload PDF resumes (multiple allowed)
    2. **Configure job description**: 
       - Use the default sample, OR
       - Upload your own job description (.txt file)
    3. **Screen resumes**: Click the "Screen Resumes" button
    4. **Review results**: 
       - Candidates ranked by relevance score (0-100%)
       - See matching keywords and detected skills
       - Download results as CSV for further analysis
    
    **Note**: This is a basic NLP implementation. For production use, consider:
    - Adding named entity recognition (for experience/extraction)
    - Using transformer models (e.g., BERT) for better semantic matching
    - Implementing experience/year extraction
    """)