# Resume ATS Agent

A resume analysis and tailoring assistant that compares a resume against a job description, extracts ATS-relevant keywords, identifies missing skills, and generates truthful resume-improvement suggestions.

> This project improves alignment with a job description but does not guarantee ATS success, interviews, or job offers.

## Features

- Parse resume text
- Parse job descriptions
- Extract keywords and required skills
- Identify matched and missing keywords
- Generate resume improvement suggestions
- Draft customized professional summaries
- Draft achievement-focused bullet points
- Export ATS alignment reports

## Tech Stack

- Python
- Pandas
- scikit-learn
- Sentence Transformers
- Streamlit
- python-docx
- OpenPyXL

## Project Structure

```text
Resume-ATS-Agent/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── app.py
├── src/
│   ├── resume_parser.py
│   ├── jd_parser.py
│   ├── ats_scorer.py
│   ├── resume_tailor.py
│   └── report_generator.py
├── data/
├── docs/
├── assets/
├── sample_outputs/
└── tests/
```

## Workflow

```text
Resume + Job Description
        ↓
Keyword Extraction
        ↓
Skill Match Analysis
        ↓
Missing Skill Detection
        ↓
ATS Alignment Score
        ↓
Tailored Suggestions
        ↓
Resume Report
```

## Installation

```bash
git clone https://github.com/vamshi-krishna-challa/Resume-ATS-Agent.git
cd Resume-ATS-Agent
pip install -r requirements.txt
```

## Usage

```bash
streamlit run app.py
```

## Responsible Use

This project should only be used to improve wording, relevance, and formatting. It should never fabricate experience, skills, publications, degrees, certifications, or employment history.

## Future Improvements

- DOCX resume generation
- PDF resume export
- Job-specific cover letter generation
- Embedding-based semantic matching
- Multiple resume versions
- Application tracker integration

## Author

**Vamshi Krishna Challa**  
Ph.D. Student, Computational Analysis and Modeling  
Louisiana Tech University
