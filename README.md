# 🤖 AI Resume Screener

### AI-Powered Resume Screening and Candidate Ranking System

An intelligent resume screening application that leverages Artificial Intelligence (AI), Natural Language Processing (NLP), and Machine Learning techniques to analyze resumes, extract relevant information, and rank candidates based on job requirements.

The system aims to simplify recruitment by automating resume screening and helping recruiters identify suitable candidates efficiently.

---

## 📌 Project Overview

The **AI Resume Screener** is an AI-based application designed to automate the initial recruitment and candidate selection process.

Traditional recruitment involves manually reviewing hundreds of resumes, which is time-consuming and requires significant effort.

This project provides an automated solution where recruiters can upload resumes, analyze candidate information, identify relevant skills, and evaluate candidates according to job requirements.

The application combines a user-friendly frontend with an intelligent backend to provide efficient resume analysis and candidate ranking.

---

## ✨ Key Features

- 📄 **Resume Upload:** Upload candidate resumes for automated screening.
- 🤖 **AI-Based Analysis:** Analyze resume content using AI and NLP techniques.
- 🔍 **Information Extraction:** Extract relevant candidate details and skills.
- 🎯 **Job Matching:** Evaluate resumes against job requirements.
- 📊 **Candidate Ranking:** Rank candidates based on their relevance.
- ⚡ **Automated Screening:** Reduce manual resume screening efforts.
- 🖥️ **Interactive Dashboard:** User-friendly application interface.
- 📈 **Analysis Results:** Display candidate evaluation and screening results.

---

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Languages | Python, JavaScript |
| Frontend | React.js |
| Backend | FastAPI |
| AI / ML | Machine Learning, Natural Language Processing |
| API | REST API |
| Development Environment | Visual Studio Code |
| Version Control | Git, GitHub |

---

## 🏗️ System Architecture

The application follows a frontend-backend architecture.

```text
                 USER
                   |
                   ▼
            React.js Frontend
                   |
                   ▼
             FastAPI Backend
                   |
                   ▼
            Resume Processing
                   |
                   ▼
             AI / NLP Module
                   |
                   ▼
          Information Extraction
                   |
                   ▼
          Candidate Evaluation
                   |
                   ▼
            Candidate Ranking
                   |
                   ▼
             Results Dashboard
```

---

## 📂 Project Structure

```text
AI-Resume-Screener/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── Other backend files
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── Other frontend files
│
├── README.md
└── .gitignore
```

*Note: The above structure is illustrative. Actual files may vary depending on the project implementation.*

---

## ⚙️ Installation and Setup

Follow these steps to download and run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/2203047/AI-Resume-Screener.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Resume-Screener
```

### 3. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the backend server:

```bash
uvicorn main:app --reload
```

Backend server:

```text
http://127.0.0.1:8000
```

### 4. Frontend Setup

Open another terminal in VS Code.

Navigate to the frontend directory:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Start the frontend development server:

```bash
npm run dev
```

Open the local URL displayed in the terminal to access the application.

---

## 🔄 Working Process

The AI Resume Screener follows these steps:

1. The user opens the application.
2. The user uploads candidate resumes.
3. The FastAPI backend receives the uploaded files.
4. The system processes the resume content.
5. AI and NLP techniques analyze relevant candidate information.
6. The system extracts skills and other relevant details.
7. Candidate profiles are evaluated against job requirements.
8. Candidates are ranked according to their matching relevance.
9. The results are displayed through the application dashboard.

---

## 🎯 Applications

- Corporate recruitment and hiring.
- Human Resource Management.
- College placement departments.
- Recruitment agencies.
- Automated candidate screening.
- Skill-based candidate evaluation.
- Resume analysis and comparison.

---

## 🚀 Future Enhancements

The project can be extended with the following features:

- Integration with advanced Large Language Models (LLMs).
- Improved semantic resume matching.
- Support for additional resume file formats.
- Advanced candidate ranking algorithms.
- Integration with online recruitment platforms.
- Advanced analytics and reporting dashboard.
- Explainable AI for transparent candidate evaluation.
- Multi-language resume processing.

---

## 🔐 Security and Privacy

- Protect sensitive candidate information.
- Store API keys and credentials in environment variables.
- Avoid uploading confidential resumes to public repositories.
- Implement appropriate authentication and authorization.
- Validate uploaded files before processing.

---

## 👨‍💻 Project Information

| Field | Details |
|---|---|
| Project Name | AI Resume Screener |
| Project Domain | Artificial Intelligence and Machine Learning |
| Frontend | React.js |
| Backend | Python, FastAPI |
| AI Technologies | NLP and Machine Learning |
| Version Control | Git and GitHub |

**GitHub Repository:**  
https://github.com/2203047/AI-Resume-Screener

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

To contribute:

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a Pull Request.

---

## ⭐ Support

If you find this project useful, please consider giving this repository a ⭐ Star on GitHub.

Your support and feedback are appreciated!

---

### Built with ❤️ using Artificial Intelligence and Machine Learning.

**AI Resume Screener | Automating Recruitment Through AI**