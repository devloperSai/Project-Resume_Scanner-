# Resume Scanner App

A powerful and intelligent resume scanning application built with Streamlit that automatically matches resumes with job descriptions using NLP and machine learning techniques.

## 📋 Overview

The Resume Scanner App helps recruiters and HR professionals efficiently filter and match resumes against job descriptions. It extracts key information from candidate resumes, compares skills using TF-IDF vectorization and cosine similarity, and provides a ranked list of the most suitable candidates.

## ✨ Features

- **PDF Processing**: Extracts text from resume and job description PDFs
- **Smart Text Cleaning**: Removes special characters and normalizes whitespace
- **Skill Extraction**: Identifies 50+ technical and professional skills from resumes
- **Resume Matching**: Uses TF-IDF vectorization and cosine similarity for intelligent matching
- **Contact Information Extraction**: Automatically extracts email and phone numbers
- **Keyword Boost**: Applies additional scoring for MERN stack and web development keywords
- **Batch Processing**: Scans multiple resumes in a single operation
- **Interactive UI**: User-friendly Streamlit interface with:
  - Folder path input for resume batch processing
  - PDF file uploader for job descriptions
  - Real-time matching results with detailed candidate information
  - Download buttons for matched resumes
  - Sortable results table (highest match scores first)

## 🛠️ Technology Stack

- **Python 3.7+**
- **Streamlit**: Web application framework
- **scikit-learn**: Machine learning and text vectorization
- **PyPDF2**: PDF text extraction
- **NumPy**: Numerical computations
- **Pandas**: Data processing and visualization

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd ResumeScanner(proj)
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

1. **Start the application**
   ```bash
   streamlit run resume_scanner_2.py
   ```

2. **In the web interface:**
   - Enter the folder path containing candidate resumes (default: `C:\ResumeScanner(proj)\Resumes`)
   - Upload a PDF file containing the job description
   - Click to process and view matched candidates

3. **Results**
   - Candidates are ranked by match score (0-100%)
   - Only candidates with >50% match score are displayed
   - Contact information (email, phone) is automatically extracted
   - Download buttons allow you to quickly access matched resumes

## 📊 Matching Algorithm

The app uses a two-tier matching approach:

1. **TF-IDF Vectorization**: Converts resume and job description skills into numerical vectors
2. **Cosine Similarity**: Calculates similarity score between vectors (0-1)
3. **Keyword Boost**: Adds 5% bonus for each detected MERN/web development keyword
4. **Final Score**: Combines TF-IDF and keyword scores, capped at 100%

**Match Threshold**: Only candidates with ≥50% match score are displayed

## 🎯 Supported Skills

The app recognizes 50+ technical skills including:
- Languages: Python, Java, JavaScript, R, SQL
- Frameworks: React.js, Node.js, Django, Spring Boot
- Data Tools: TensorFlow, PyTorch, Scikit-learn, Pandas
- Cloud Platforms: AWS, Azure, GCP
- Databases: MySQL, PostgreSQL, MongoDB, Cassandra
- DevOps: Docker, Kubernetes, Jenkins, Git

## 📁 Project Structure

```
ResumeScanner(proj)/
├── resume_scanner_2.py      # Main application file
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── Resumes/                # Folder containing candidate resume PDFs
├── job_desription/         # Sample job description files
└── uploads/                # Temporary upload directory
```

## 🔧 Configuration

### Resume Folder Path
Default: `C:\ResumeScanner(proj)\Resumes`

You can change this in the application UI to point to any folder containing resume PDFs.

### Match Threshold
Currently set to 50%. To adjust, modify this line in the code:
```python
if score > 0.5:  # Change 0.5 to your desired threshold
```

## 📝 Input Requirements

### Resume PDFs
- Format: PDF (.pdf)
- Must contain extractable text (not scanned images)
- Should include skills, contact information, and experience

### Job Description PDF
- Format: PDF (.pdf)
- First non-empty line is extracted as company name
- Should include required skills and qualifications

## 🐛 Troubleshooting

### "No text extracted from PDF"
- Ensure PDFs are not scanned images
- Use PDF files with selectable text
- Try converting images to searchable PDFs

### "Directory does not exist"
- Verify the folder path is correct
- Use forward slashes (/) or escaped backslashes (\\)
- Ensure the folder contains PDF files

### No matching candidates
- Check if resumes match job requirements (>50% threshold)
- Verify skills are correctly written in resumes and job description
- Review the extracted text for formatting issues

## 📧 Contact Information Extraction

### Email
- Regex pattern: `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}`
- Example: `john.doe@example.com`

### Phone Number
- Regex pattern: `(\+?\d{1,2}\s?)?(\(?\d{3}\)?[\s.-]?)?\d{3}[\s.-]?\d{4}`
- Examples: `+1-555-123-4567`, `(555) 123-4567`, `555.123.4567`

## 🔒 Data Privacy

- All processing happens locally on your machine
- No data is sent to external servers
- Uploaded files are processed in memory
- Resume files are only accessed from the specified folder

## 📈 Performance

- Batch processing speed depends on:
  - Number of resumes
  - PDF file sizes
  - System specifications
- Typical processing: ~0.5-2 seconds per resume

## 🎓 How It Works

1. **Text Extraction**: Extracts text from PDF files using PyPDF2
2. **Text Cleaning**: Removes special characters and normalizes spacing
3. **Skill Recognition**: Identifies predefined technical skills using regex patterns
4. **Vectorization**: Converts text to TF-IDF vectors for numerical comparison
5. **Similarity Calculation**: Uses cosine similarity to measure resume-job alignment
6. **Bonus Scoring**: Applies additional weight to commonly required web tech skills
7. **Ranking**: Sorts candidates by final match score in descending order

## 📄 License

This project is provided as-is for recruitment and HR purposes.

## 🤝 Contributing

For improvements or bug fixes, please modify the `resume_scanner_2.py` file and test thoroughly.

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Verify all PDF files are readable and contain text
3. Ensure all dependencies are correctly installed

---

**Version**: 2.0  
**Last Updated**: February 2026  
**Python Version**: 3.7+
