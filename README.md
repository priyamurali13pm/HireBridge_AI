# 💼 HireBridge AI – AI Career Decision Agent

## Overview

HireBridge AI is an AI-powered Career Decision Agent that helps students, freshers, and career-break professionals evaluate their readiness for a target job role.

Instead of only matching keywords, HireBridge AI analyzes resumes, identifies missing skills, estimates career readiness, and generates personalized recruiter-style feedback with actionable learning recommendations.

---

## Problem Statement

Many candidates fail to receive interview calls because they do not know:

- Which skills are missing
- Whether their resume matches the target role
- How recruiters evaluate resumes
- What to improve before applying

Existing resume checkers mainly focus on ATS keywords and provide generic suggestions.

HireBridge AI acts as an AI Career Decision Agent that provides structured, evidence-based guidance before candidates apply.

---

## Solution

The system combines deterministic resume analysis with Gemini-powered recruiter reasoning.

Pipeline:

Resume Upload
↓
Resume Text Extraction
↓
Skill Extraction
↓
Skill Gap Analysis
↓
Career Readiness Score
↓
Learning Roadmap
↓
AI Recruiter Diagnostic
↓
Career Recommendation

---

## 🏗️ System Architecture
![HireBridge AI Architecture](images/architecture.png)


                   HireBridge AI

                     User
                       │
                       ▼
             Google ADK Root Agent
                       │
      ┌────────────────┼────────────────┐
      │                │                │
      ▼                ▼                ▼
 Resume Tool    Skill Extraction   Skill Gap Tool
      │                │                │
      └────────────────┼────────────────┘
                       ▼
              Decision Tool
                       ▼
              Roadmap Tool
                       ▼
      Gemini Recruiter Diagnostic
                       ▼
            Streamlit Dashboard
                       ▼
           Career Recommendation


The Google ADK Root Agent orchestrates multiple specialized tools to analyze a candidate's resume.

Each tool performs a dedicated task such as resume extraction, skill identification, skill-gap analysis, career readiness scoring,     roadmap generation, and AI recruiter evaluation using Gemini.

This modular architecture makes the system scalable, maintainable, and easy to extend with additional tools in the future.

---

## Key Features

- Resume PDF Analysis
- Skill Extraction
- Missing Skill Detection
- Career Readiness Score
- Personalized Learning Roadmap
- AI Recruiter Diagnostic
- ATS-style Resume Feedback
- Profile Score

---

## Technology Stack

- Python
- Google ADK
- Gemini API
- Streamlit
- PyMuPDF
- JSON
- Git/GitHub

## Development Tools

- Google AI Studio
- Google ADK
- Gemini API
- Streamlit
- VS Code
- Git & GitHub

---

## Google AI Agents Course Concepts Demonstrated

### ✅ Agent (ADK)

- Built using Google ADK
- Modular AI Career Decision Agent
- Agent orchestrates multiple resume analysis tools

### ✅ Tool-based Architecture

The agent coordinates several tools:

- Resume Extraction Tool
- Skill Extraction Tool
- Skill Gap Tool
- Decision Tool
- Roadmap Tool
- Recruiter Diagnostic Tool

### ✅ Security

- API keys stored in `.env`
- `.gitignore` excludes secrets
- Sensitive credentials are not committed

### ✅ Deployability

The project is designed as a Streamlit application and can be deployed with minimal configuration.

---

## Project Structure

```text
HireBridge_AI/
│
├── agent/
├── hirebridge_adk/
├── tools/
├── uploads/
├── app.py
├── requirements.txt
└── README.md
```

---

## Future Enhancements

- MCP integration
- LinkedIn profile analysis
- GitHub portfolio evaluation
- Multi-agent collaboration
- Interview simulation
- Cloud deployment

---

## Author

**Priyadarshini**

AI/ML Enthusiast | Data Science Aspirant