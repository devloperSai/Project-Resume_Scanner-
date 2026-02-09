# import streamlit as st
# from sklearn.metrics.pairwise import cosine_similarity
# import re
# import numpy as np
# import PyPDF2
# from sklearn.feature_extraction.text import TfidfVectorizer
# import os
# import pandas as pd

# # Function to clean text (remove special characters, extra whitespace)
# def clean_text(text):
#     text = re.sub(r'[^a-zA-Z0-9\s.,-@|]', ' ', text)
#     text = re.sub(r'\s+', ' ', text).strip()
#     return text

# # Function to extract text from PDF
# def extract_text_from_pdf(pdf_path=None, pdf_file=None):
#     text = ""
#     try:
#         if pdf_path:
#             with open(pdf_path, "rb") as file:
#                 reader = PyPDF2.PdfReader(file)
#                 for page in reader.pages:
#                     extracted = page.extract_text()
#                     if extracted:
#                         text += extracted + "\n"
#         elif pdf_file:
#             reader = PyPDF2.PdfReader(pdf_file)
#             for page in reader.pages:
#                 extracted = page.extract_text()
#                 if extracted:
#                     text += extracted + "\n"
#     except Exception as e:
#         st.error(f"Error reading PDF: {e}")
#     return clean_text(text)

# # Function to extract key details from resumes (Email, Mobile)
# def extract_resume_details(text):
#     details = {"Email": "", "Mobile": ""}
    
#     # Extract Email
#     email_match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
#     if email_match:
#         details["Email"] = email_match.group(0)
#     else:
#         details["Email"] = "Not Found"
    
#     # Extract Mobile Number
#     mobile_match = re.search(r"(\+?\d{1,2}\s?)?(\(?\d{3}\)?[\s.-]?)?\d{3}[\s.-]?\d{4}", text)
#     if mobile_match:
#         details["Mobile"] = mobile_match.group(0).replace(" ", "").replace("-", "").replace(".", "")
#     else:
#         details["Mobile"] = "Not Found"
    
#     return details

# # Function to extract skills
# def extract_skills(text):
#     skills_pattern = re.compile(r"\b(Python|Machine Learning|NLP|AI|Deep Learning|Data Science|SQL|Big Data|Hadoop|Spark|Power BI|Tableau|Data Engineering|AWS|GCP|Azure|Java|R|TensorFlow|PyTorch|Scikit-learn|Keras|Hugging Face|Excel|SAS|Matplotlib|Seaborn|D3.js|MySQL|PostgreSQL|MongoDB|Cassandra|Docker|Kubernetes|Jenkins|Git|Ansible|GenAI|LLMs|Snowflake|HTML5|CSS3|JavaScript|React.js|Node.js|Express.js|Cloudinary|MapBox|Multer|Bootstrap|EJS|RESTful|MERN|MVC)\b", re.IGNORECASE)
#     return list(set(skills_pattern.findall(text)))

# # Function to generate text embeddings
# def get_text_embedding(texts):
#     vectorizer = TfidfVectorizer(stop_words='english')
#     return vectorizer.fit_transform(texts).toarray()

# # Function to match resume with job description
# def match_resume(resume_text, job_description):
#     resume_details = extract_resume_details(resume_text)
#     job_skills = extract_skills(job_description)
#     resume_skills = extract_skills(resume_text)
    
#     resume_summary = " ".join(resume_skills) if resume_skills else " "
#     job_summary = " ".join(job_skills)
    
#     embeddings = get_text_embedding([resume_summary, job_summary])
#     resume_embedding, job_embedding = embeddings[0].reshape(1, -1), embeddings[1].reshape(1, -1)
    
#     similarity_score = cosine_similarity(resume_embedding, job_embedding)[0][0]
    
#     # Keyword matching boost
#     keywords = ["html5", "css3", "javascript", "react.js", "node.js", "express.js", "mongodb", "mysql", "git", "mern", "mvc", "restful", "cloudinary", "mapbox", "multer", "bootstrap", "ejs"]
#     keyword_score = sum(0.05 for keyword in keywords if keyword in resume_text.lower())
    
#     # Combine TF-IDF and keyword score (cap at 1.0)
#     final_score = min(1.0, similarity_score + keyword_score)
#     return final_score, resume_details

# # Streamlit app
# st.title("Resume Scanner App")
# st.write("Enter the path to the folder containing resume PDFs and upload a job description PDF.")

# # Text input for resume folder path
# resume_folder_path = st.text_input("Enter Resume Folder Path (e.g., C:\\ResumeScanner(proj)\\Resumes)", "C:\\ResumeScanner(proj)\\Resumes")

# # File uploader for job description PDF
# job_pdf = st.file_uploader("Upload Job Description PDF", type=["pdf"])

# if job_pdf is not None and resume_folder_path:
#     # Extract text from uploaded job description PDF
#     job_description = extract_text_from_pdf(pdf_file=job_pdf)
#     if not job_description:
#         st.error("No text extracted from the uploaded job description PDF. Please check the file.")
#     else:
#         # Extract company name from job description (first non-empty line)
#         company_name = "Unknown Company"
#         lines = job_description.split("\n")
#         for line in lines:
#             if line.strip():
#                 company_name = line.strip()
#                 break
        
#         st.write("### Job Description")
#         st.text_area("Extracted Job Description", job_description, height=200)
#         st.write(f"**Company**: {company_name}")
        
#         # Check if resume directory exists
#         if not os.path.exists(resume_folder_path):
#             st.error(f"Error: Directory {resume_folder_path} does not exist. Please check the path and try again.")
#         else:
#             # Get all resume PDFs
#             resume_pdfs = [f for f in os.listdir(resume_folder_path) if f.lower().endswith(".pdf")]
#             if not resume_pdfs:
#                 st.error(f"No PDF files found in {resume_folder_path}. Add your resume PDFs and try again.")
#             else:
#                 st.write(f"Found resume PDFs in {resume_folder_path}: {resume_pdfs}")
                
#                 matched_candidates = []
                
#                 for pdf in resume_pdfs:
#                     pdf_path = os.path.join(resume_folder_path, pdf)
#                     resume_text = extract_text_from_pdf(pdf_path=pdf_path)
#                     if not resume_text:
#                         st.warning(f"No text extracted from {pdf}")
#                         continue
#                     score, details = match_resume(resume_text, job_description)
#                     if score > 0.5:
#                         matched_candidates.append({
#                             "Email ID": details["Email"],
#                             "Mobile No": details["Mobile"],
#                             "Match Score (%)": round(score * 100, 2)
#                         })
                
#                 # Sort candidates by score (highest first)
#                 matched_candidates.sort(key=lambda x: x["Match Score (%)"], reverse=True)
                
#                 # Display matched candidates
#                 st.write("### Matched Candidates")
#                 if matched_candidates:
#                     # Convert to DataFrame for Streamlit display
#                     df = pd.DataFrame(matched_candidates)
#                     st.dataframe(df.style.format({"Match Score (%)": "{:.2f}"}))
#                 else:
#                     st.write("No candidates matched the job criteria.")
# else:
#     st.info("Please enter a valid resume folder path and upload a job description PDF to start scanning.")



import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity
import re
import numpy as np
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
import os
import pandas as pd

# Function to clean text (remove special characters, extra whitespace)
def clean_text(text):
    text = re.sub(r'[^a-zA-Z0-9\s.,-@|]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Function to extract text from PDF
def extract_text_from_pdf(pdf_path=None, pdf_file=None):
    text = ""
    try:
        if pdf_path:
            with open(pdf_path, "rb") as file:
                reader = PyPDF2.PdfReader(file)
                for page in reader.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text += extracted + "\n"
        elif pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
    return clean_text(text)

# Function to extract key details from resumes (Email, Mobile)
def extract_resume_details(text):
    details = {"Email": "", "Mobile": ""}
    
    # Extract Email
    email_match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    if email_match:
        details["Email"] = email_match.group(0)
    else:
        details["Email"] = "Not Found"
    
    # Extract Mobile Number
    mobile_match = re.search(r"(\+?\d{1,2}\s?)?(\(?\d{3}\)?[\s.-]?)?\d{3}[\s.-]?\d{4}", text)
    if mobile_match:
        details["Mobile"] = mobile_match.group(0).replace(" ", "").replace("-", "").replace(".", "")
    else:
        details["Mobile"] = "Not Found"
    
    return details

# Function to extract skills
def extract_skills(text):
    skills_pattern = re.compile(r"\b(Python|Machine Learning|NLP|AI|Deep Learning|Data Science|SQL|Big Data|Hadoop|Spark|Power BI|Tableau|Data Engineering|AWS|GCP|Azure|Java|R|TensorFlow|PyTorch|Scikit-learn|Keras|Hugging Face|Excel|SAS|Matplotlib|Seaborn|D3.js|MySQL|PostgreSQL|MongoDB|Cassandra|Docker|Kubernetes|Jenkins|Git|Ansible|GenAI|LLMs|Snowflake|HTML5|CSS3|JavaScript|React.js|Node.js|Express.js|Cloudinary|MapBox|Multer|Bootstrap|EJS|RESTful|MERN|MVC)\b", re.IGNORECASE)
    return list(set(skills_pattern.findall(text)))

# Function to generate text embeddings
def get_text_embedding(texts):
    vectorizer = TfidfVectorizer(stop_words='english')
    return vectorizer.fit_transform(texts).toarray()

# Function to match resume with job description
def match_resume(resume_text, job_description):
    resume_details = extract_resume_details(resume_text)
    job_skills = extract_skills(job_description)
    resume_skills = extract_skills(resume_text)
    
    resume_summary = " ".join(resume_skills) if resume_skills else " "
    job_summary = " ".join(job_skills)
    
    embeddings = get_text_embedding([resume_summary, job_summary])
    resume_embedding, job_embedding = embeddings[0].reshape(1, -1), embeddings[1].reshape(1, -1)
    
    similarity_score = cosine_similarity(resume_embedding, job_embedding)[0][0]
    
    # Keyword matching boost
    keywords = ["html5", "css3", "javascript", "react.js", "node.js", "express.js", "mongodb", "mysql", "git", "mern", "mvc", "restful", "cloudinary", "mapbox", "multer", "bootstrap", "ejs"]
    keyword_score = sum(0.05 for keyword in keywords if keyword in resume_text.lower())
    
    # Combine TF-IDF and keyword score (cap at 1.0)
    final_score = min(1.0, similarity_score + keyword_score)
    return final_score, resume_details

# Streamlit app
st.title("Resume Scanner App")
st.write("Enter the path to the folder containing resume PDFs and upload a job description PDF.")

# Text input for resume folder path
resume_folder_path = st.text_input("Enter Resume Folder Path (e.g., C:\\ResumeScanner(proj)\\Resumes)", "C:\\ResumeScanner(proj)\\Resumes")

# File uploader for job description PDF
job_pdf = st.file_uploader("Upload Job Description PDF", type=["pdf"])

if job_pdf is not None and resume_folder_path:
    # Extract text from uploaded job description PDF
    job_description = extract_text_from_pdf(pdf_file=job_pdf)
    if not job_description:
        st.error("No text extracted from the uploaded job description PDF. Please check the file.")
    else:
        # Extract company name from job description (first non-empty line)
        company_name = "Unknown Company"
        lines = job_description.split("\n")
        for line in lines:
            if line.strip():
                company_name = line.strip()
                break
        
        st.write("### Job Description")
        st.text_area("Extracted Job Description", job_description, height=200)
        st.write(f"**Company**: {company_name}")
        
        # Check if resume directory exists
        if not os.path.exists(resume_folder_path):
            st.error(f"Error: Directory {resume_folder_path} does not exist. Please check the path and try again.")
        else:
            # Get all resume PDFs
            resume_pdfs = [f for f in os.listdir(resume_folder_path) if f.lower().endswith(".pdf")]
            if not resume_pdfs:
                st.error(f"No PDF files found in {resume_folder_path}. Add your resume PDFs and try again.")
            else:
                st.write(f"Found {len(resume_pdfs)} resume PDF(s) in {resume_folder_path}")
                
                matched_candidates = []
                
                for pdf in resume_pdfs:
                    pdf_path = os.path.join(resume_folder_path, pdf)
                    resume_text = extract_text_from_pdf(pdf_path=pdf_path)
                    if not resume_text:
                        st.warning(f"No text extracted from {pdf}")
                        continue
                    score, details = match_resume(resume_text, job_description)
                    if score > 0.5:
                        matched_candidates.append({
                            "Resume File": pdf,
                            "Email ID": details["Email"],
                            "Mobile No": details["Mobile"],
                            "Match Score (%)": round(score * 100, 2)
                        })
                
                # Sort candidates by score (highest first)
                matched_candidates.sort(key=lambda x: x["Match Score (%)"], reverse=True)
                
                # Display matched candidates
                st.write("### Matched Candidates")
                if matched_candidates:
                    st.write(f"**Total Matches:** {len(matched_candidates)}")
                    
                    # Display candidates with download buttons
                    for idx, candidate in enumerate(matched_candidates):
                        col1, col2, col3, col4, col5 = st.columns([3, 4, 2, 2, 2])
                        
                        with col1:
                            st.write(f"**📄 {candidate['Resume File']}**")
                        with col2:
                            st.write(f"📧 {candidate['Email ID']}")
                        with col3:
                            st.write(f"📱 {candidate['Mobile No']}")
                        with col4:
                            st.write(f"**🎯 {candidate['Match Score (%)']}%**")
                        with col5:
                            # Download button for resume
                            resume_path = os.path.join(resume_folder_path, candidate['Resume File'])
                            try:
                                with open(resume_path, "rb") as file:
                                    file_data = file.read()  # Read the file data first
                                    st.download_button(
                                        label="⬇️ Download",
                                        data=file_data,  # Pass the data, not the file object
                                        file_name=candidate['Resume File'],
                                        mime="application/pdf",
                                        key=f"download_{idx}"
                                    )
                            except Exception as e:
                                st.error(f"Error: {e}")
                        
                        st.divider()
                    
                    # Also show table view
                    st.write("### Table View")
                    df = pd.DataFrame(matched_candidates)
                    st.dataframe(
                        df.style.format({"Match Score (%)": "{:.2f}"}),
                        use_container_width=True,
                        hide_index=True
                    )
                else:
                    st.write("No candidates matched the job criteria (threshold: 50%).")
else:
    st.info("Please enter a valid resume folder path and upload a job description PDF to start scanning.")