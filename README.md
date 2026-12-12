# 💼 HireBridge AI – AI Career Decision Agent

### AI Career Decision Agent: resume analysis, skill gaps, and a recruiter-style diagnostic

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://hirebridgeai-ffhr38qxbagsbus5xtlmgc.streamlit.app/)

**Live Demo:** https://hirebridgeai-ffhr38qxbagsbus5xtlmgc.streamlit.app/

> If the app has been idle, it may show a "sleeping" screen. Click the button to wake it up and wait about a minute.
>
> Please do not upload resumes that contain sensitive personal information to the public demo.

HireBridge AI helps a job seeker understand how ready they are for a target role. You upload a resume as a PDF, and the app finds your skills, compares them with what the role needs, shows what is missing, scores your readiness, builds a learning roadmap, and gives a recruiter-style review of the resume using Gemini.

---

## 🎯 Problem Statement

Interview and job preparation is often fragmented and generic. Candidates rarely know which skills they are missing for a role, how a recruiter or an applicant tracking system (ATS) would read their resume, or what to improve first.

## 💡 Solution

HireBridge AI brings these answers into one place. From a single resume upload, it produces:

- The skills found in the resume
- The skills missing for the target role, each with a priority weight
- A career readiness score out of 100 and a verdict
- A personalized learning roadmap
- A recruiter-style diagnostic powered by Gemini: profile score, ATS score, strengths, resume problems, the single highest-leverage fix, and a recommendation on whether to apply

---

## 🚀 Key Features

### 📄 1. Resume Reading
Extracts text from an uploaded PDF resume using PyMuPDF.

### 🧩 2. Skill Detection and Gap Analysis
Finds the skills present in the resume and compares them with the skills the target role needs. Each missing skill carries a priority weight.

### 🎯 3. Career Readiness Score
Turns the weight of the missing skills into a readiness score out of 100 and a plain-language verdict.

### 🗺️ 4. Learning Roadmap
Builds a step-by-step roadmap from the missing skills, so the candidate knows what to learn first.

### 🧑‍💼 5. Recruiter Diagnostic (Gemini)
Sends the resume and target role to Gemini 2.5 Flash, which acts as a senior technical recruiter and returns:

- Profile score and ATS score
- Strengths
- Resume problems
- The highest-leverage fix
- A recommendation: **Ready to Apply**, **Apply After Resume Improvements**, or **Strengthen Profile Before Applying**

---

## Screenshots

### Home: Resume Upload
Upload your resume as a PDF to start the career analysis.

![Home page](screenshots/hire_home.png)

### Readiness Score
Shows how ready your resume is for your target role, based on the skills found and the skills missing.

![Readiness score](screenshots/hire_score.png)

### Areas to Fix
Highlights the gaps to work on to improve your profile.

![Areas to fix](screenshots/hire_fix.png)

### Recruiter Diagnostic
Gemini-powered feedback on your resume from a recruiter's point of view.

![Recruiter diagnostic](screenshots/hire_recruiter.png)

---

## 🏗️ How It Works

```text
        Resume (PDF)
             │
             ▼
     Extract resume text
             │
             ▼
       Detect skills
             │
             ▼
   Compare with role skills
             │
     ┌───────┴────────┐
     ▼                ▼
 Missing skills   Recruiter diagnostic
 + weights        (Gemini 2.5 Flash)
     │                │
     ▼                │
 Readiness score      │
 + verdict            │
     │                │
     ▼                │
 Learning roadmap     │
     │                │
     └───────┬────────┘
             ▼
  Career Readiness Report
      (Streamlit app)
```

The skill matching and scoring are rule-based, using weighted skills. The recruiter diagnostic uses a Gemini model prompted to return structured JSON.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core language and application logic |
| **Streamlit** | Interactive web interface |
| **PyMuPDF** | Reading text from PDF resumes |
| **Gemini 2.5 Flash** | Recruiter-style resume diagnostic |
| **google-genai** | Python SDK used to call Gemini |
| **Google ADK** | Agent definition (`root_agent`) with a resume tool |
| **python-dotenv** | Loading the API key from a local `.env` file |
| **Pandas / NumPy** | Data handling |
| **Git / GitHub** | Version control |

---

## 📁 Project Structure

```text
HireBridge_AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── agent/
│   ├── __init__.py
│   ├── prompts.py
│   ├── recruiter_diagnostic.py
│   ├── recruiter_diagnostic_prompt.py
│   ├── report_generator.py
│   ├── resume_diagnostic_prompt.py
│   ├── root_agent.py
│   └── tools.py
│
└── tools/
    ├── __init__.py
    ├── career_pipeline.py
    ├── decision_tool.py
    ├── readiness_score.py
    ├── resource_tool.py
    ├── resume_tool.py
    ├── roadmap_tool.py
    ├── skill_extractor.py
    └── skill_gap_tool.py
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/priyamurali13pm/HireBridge_AI.git
cd HireBridge_AI
```

### 2. Create and activate a virtual environment

For Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

For macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your Gemini API key

Create a file named `.env` in the project folder:

```text
GOOGLE_API_KEY=your_gemini_api_key
```

You can create a key at https://ai.google.dev/gemini-api/docs/api-key.

### 5. Run the application

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

---

## ▶️ How to Use

1. Open the live demo, or run the app locally.
2. Click **Browse files** and upload a resume as a PDF.
3. Click **Analyze Resume**.
4. Read the **Career Readiness Report**: skills found, missing skills with priority, readiness score and verdict.
5. Follow the **Learning Roadmap** to see what to learn first.
6. Read the **Recruiter Diagnostic** for the profile score, ATS score, strengths, resume problems, the highest-leverage fix, and the apply recommendation.

---

## 🔐 Security

The Gemini API key is never stored in the source code. It is loaded from a local `.env` file, which is excluded from the repository through `.gitignore`. On the hosted app, the key is stored in the platform's secrets settings.

---

## ⚠️ Current Limitations

- The target role is currently set to **Data Scientist**. A role selector is a planned improvement.
- Skill matching uses a fixed set of weighted skills, so it works best for the roles and skills it was built around.
- The recruiter diagnostic reads the first part of the resume (up to 6,000 characters).
- Learning resource recommendations (`resource_tool.py`) are not yet connected to the app.
- The Google ADK agent (`root_agent.py`) is defined in the project, but the Streamlit app currently runs through the analysis pipeline in `tools/career_pipeline.py`.
- The public demo runs on a free hosting tier and depends on the Gemini API, so it can be slow, or busy at times.

---

## 🔮 Future Enhancements

- 🎯 Let the user choose the target role
- 📚 Connect learning resource recommendations to the roadmap
- 🤖 Connect the Google ADK agent to the app
- 🎤 Add mock interview practice
- 💼 Add job recommendations based on the resume
- 📄 Export the report as a PDF

---

## 👩‍💻 Author

**Priyadarshini**

Data Science & AI/ML Enthusiast

- 🔗 LinkedIn: [linkedin.com/in/priyadarshini-b-9828a3339](https://www.linkedin.com/in/priyadarshini-b-9828a3339)
- 💻 GitHub: [github.com/priyamurali13pm](https://github.com/priyamurali13pm)
