# 🤖 AI Resume Screening Agent

An AI-powered Resume Screening Agent that automatically analyzes resumes against a Job Description (JD), ranks candidates based on skill matching and semantic similarity, and provides recruiter-friendly recommendations using Natural Language Processing (NLP).

---

## 🚀 Built For

**Rooman Technologies – Junior AI Research Associate**
**24-Hour AI Agent Challenge**

---

## 📖 Project Overview

Recruiters often spend significant time manually reviewing resumes to identify suitable candidates for a job opening. This project automates the initial screening process by comparing multiple resumes against a given Job Description (JD) using Artificial Intelligence and Natural Language Processing techniques.

The AI Resume Screening Agent extracts candidate information, identifies technical skills, evaluates education and experience, computes semantic similarity between the resume and the job description, and ranks candidates based on a weighted scoring mechanism.

The system provides recruiter-friendly recommendations with reasoning and exports ranked results in both CSV and JSON formats.

This application is developed using Python and Streamlit and supports screening multiple resumes in a single execution.

## ✨ Key Features

- 📄 Upload Job Description (.txt)
- 📑 Upload Multiple Resume PDFs
- 👤 Extract Candidate Information
  - Name
  - Email
  - Phone Number
- 🛠 Extract Technical Skills
- 🎓 Detect Education
- 💼 Detect Experience
- 🤖 NLP-based Semantic Similarity
- ✅ Skill Matching
- ❌ Missing Skill Identification
- 📊 Resume Scoring
- 🏆 Candidate Ranking
- 💡 AI-based Recommendation & Reasoning
- 📁 CSV Export
- 📁 JSON Export
- 🌐 Interactive Streamlit Dashboard


## 🏗 Project Architecture

```

Job Description
        │
        ▼
 JD Skill Extraction
        │
        ▼
Resume Upload
        │
        ▼
 Resume Parsing
        │
        ▼
Information Extraction
(Name, Email, Skills,
Education, Experience)
        │
        ▼
Skill Matching
        │
        ▼
Semantic Similarity
        │
        ▼
Weighted Scoring
        │
        ▼
Candidate Ranking
        │
        ▼
Recommendation Engine
        │
        ▼
CSV / JSON Export
        │
        ▼
Streamlit Dashboard

```

## 🔄 Workflow

1. Upload the Job Description.
2. Upload one or more resumes.
3. Extract resume information.
4. Identify candidate skills.
5. Compare skills with the Job Description.
6. Calculate semantic similarity using Sentence Transformers.
7. Compute weighted scores.
8. Rank candidates.
9. Generate recruiter-friendly recommendations.
10. Export ranked results to CSV and JSON.


## 🛠 Technology Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python 3.x |
| Web Framework | Streamlit |
| NLP | Sentence Transformers, spaCy |
| PDF Parsing | pdfplumber |
| Document Processing | python-docx |
| Data Processing | Pandas |
| Machine Learning | Scikit-learn |
| Pattern Matching | Regular Expressions (re) |
| File Handling | JSON, CSV |
| Development Environment | Git Bash, VS Code |



## 📂 Project Structure

```
AI-Resume-Screening-Agent/
│
├── app.py
├── main.py
├── parser/
├── services/
├── nlp/
├── utils/
├── assets/
├── jd/
├── resumes/
├── output/
├── docs/
├── README.md
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation

1. Clone the repository

```bash
git clone https://github.com/nagesh-makanapur/AI-Resume-Screening-Agent.git
```

2. Navigate to the project directory

```bash
cd AI-Resume-Screening-Agent
```

3. Create a virtual environment

```bash
python -m venv venv
```

4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

5. Install the required dependencies

```bash
pip install -r requirements.txt
```


## ▶️ How to Run

Run the Streamlit application using:

```bash
streamlit run app.py
```

Upload:
- A Job Description (.txt)
- One or more Resume PDFs

The application will analyze, score, rank, and recommend candidates automatically.


## 📥 Sample Input

### Job Description

Required Skills:
- Java
- Spring Boot
- SQL
- Git
- REST API
- HTML
- CSS
- JavaScript
- React
- MySQL

### Resume

Upload one or more candidate resumes in **PDF** format.


## 📤 Sample Output

For each candidate, the application displays:

- Candidate Name
- Email Address
- Phone Number
- Education
- Experience
- Skill Score
- Semantic Similarity Score
- Final Resume Score
- Matched Skills
- Missing Skills
- AI Recommendation
- Ranking Position

The application also exports:

- `output/ranked_candidates.csv`
- `output/ranked_candidates.json`


## 📊 Scoring Method

The final resume score is calculated using a weighted evaluation approach:

| Evaluation Criteria | Weight |
|---------------------|--------|
| Skill Matching | 50% |
| Semantic Similarity | 20% |
| Education Match | 20% |
| Experience Match | 10% |

This weighted approach ensures that technical skills have the highest impact on the final ranking while also considering the candidate's educational background, experience, and the overall relevance of the resume to the job description.



## 🚀 Future Improvements

- Support DOCX resume parsing
- AI-powered resume feedback
- Skill gap analysis
- Interview question recommendations
- Recruiter dashboard with analytics
- Cloud deployment
- Integration with Applicant Tracking Systems (ATS)

## 👨‍💻 Author

**Nagesh Makanapur**

Computer Science and Engineering Graduate

GitHub: https://github.com/nagesh-makanapur

## ⚠️ Tradeoffs & Limitations

- Currently supports PDF resume parsing. DOCX support can be added in future versions.
- Skill extraction relies on a predefined skills database and may not detect uncommon or newly introduced technologies.
- The scoring weights are manually configured and can be customized for different hiring requirements.
- Semantic similarity depends on the Sentence Transformer model used.
- Future versions can integrate Large Language Models (LLMs) for more detailed candidate evaluation and reasoning.
