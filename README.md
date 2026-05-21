# 🧠 AI Career Roadmap Agent

> AI-powered career guidance system that generates personalized learning roadmaps for students.

**Built by Naeem Ullah ⚡ | Kirothon 2025**

---

## 📌 Overview

AI Career Roadmap Agent is a multi-agent AI system that analyzes your interests, skill level, and career goals to generate a complete personalized career roadmap. It uses 8 specialized AI agents powered by LLaMA 3.3 (via Groq API) to provide roadmaps, resources, projects, interview prep, salary insights, and weekly study plans.

---

## 🚀 Features

- ✅ Multi-Agent AI System (8 specialized agents)
- ✅ Personalized Learning Roadmap (3 phases)
- ✅ Free & Paid Resource Recommendations with clickable links
- ✅ Hands-on Project Suggestions (beginner to advanced)
- ✅ Career Timeline & Salary Insights (PKR + Remote + Freelance)
- ✅ Skill Assessment Quiz (auto-adjusts difficulty)
- ✅ Progress Tracker with Achievement Badges (🌱 ⚡ 🏆)
- ✅ AI Interview Preparation (Technical, Behavioral, HR)
- ✅ Weekly Study Plan (4-week calendar view)
- ✅ AI Resume Builder with ATS Score
- ✅ PDF Export (professional multi-page document)
- ✅ Urdu/English Language Support (اردو / EN)
- ✅ User Authentication (Login/Signup + Google OAuth UI)
- ✅ Dashboard with Saved Roadmaps History
- ✅ Community Leaderboard

---

## 🤖 AI Agents

| # | Agent | Role |
|---|-------|------|
| 1 | Intake Agent | Collects and processes user profile |
| 2 | Roadmap Agent | Generates 3-phase learning path |
| 3 | Resource Agent | Finds courses, tutorials & certifications |
| 4 | Project Agent | Suggests hands-on projects by difficulty |
| 5 | Quiz Agent | Assesses current skill level (5 MCQs) |
| 6 | Interview Agent | Prepares interview questions & answers |
| 7 | Salary Agent | Shows Pakistan & remote market rates |
| 8 | Weekly Plan Agent | Creates 4-week daily study schedule |
| 9 | Resume Agent | Builds ATS-optimized resume content |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | HTML + Tailwind CSS (CDN) |
| Backend | Python + FastAPI + Uvicorn |
| AI Model | LLaMA 3.3 70B via Groq API |
| Database | localStorage (client-side) |
| PDF Export | jsPDF (CDN) |
| API Format | REST JSON |

---

## 📁 Project Structure

```
AI-Career-Roadmap-Agent/
├── README.md
├── requirements.txt
├── .env
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── orchestrator.py
│   └── agents/
│       ├── __init__.py
│       ├── intake_agent.py
│       ├── roadmap_agent.py
│       ├── resource_agent.py
│       ├── project_agent.py
│       ├── quiz_agent.py
│       ├── interview_agent.py
│       ├── salary_agent.py
│       ├── weekly_plan_agent.py
│       └── resume_agent.py
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
└── .kiro/
    └── agents/
        └── study-assistant.md
```

---

## ⚡ Quick Start

### Prerequisites

- Python 3.10+
- Groq API Key (free at [console.groq.com](https://console.groq.com))

### Installation

```bash
# 1. Clone the project
cd AI-Career-Roadmap-Agent

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Add your Groq API key
# Edit .env file:
GROQ_API_KEY=your_groq_api_key_here

# 4. Start the server
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 5. Open in browser
# http://localhost:8000
```

---

## 🔑 Environment Variables

| Variable | Description |
|----------|-------------|
| `GROQ_API_KEY` | Your Groq API key for LLaMA 3.3 access |

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Serves frontend HTML |
| GET | `/api` | API health check |
| POST | `/generate` | Generate full career roadmap |
| POST | `/quiz` | Generate skill assessment quiz |
| POST | `/resume` | Generate ATS resume content |

### Request Body (`/generate`)

```json
{
  "interest": "AI",
  "level": "beginner",
  "goal": "Get a Job"
}
```

### Response

```json
{
  "success": true,
  "user_profile": { ... },
  "roadmap": { "phases": [...] },
  "resources": { "free_resources": [...], "certifications": [...] },
  "projects": { "projects": [...] },
  "interview": { "role": "...", "questions": [...], "tips": [...] },
  "salary": { "roles": [...], "market_trend": "..." },
  "weekly_plan": { "weeks": [...] }
}
```

---

## 🎯 Supported Career Paths

- 🤖 Artificial Intelligence (AI/ML)
- 🌐 Web Development (Full Stack)
- 📊 Data Science & Analytics
- 🔒 Cybersecurity
- ☁️ Cloud Computing & DevOps

---

## 🏆 Achievement System

| Badge | Requirement |
|-------|-------------|
| 🌱 Getting Started | Complete your first skill |
| ⚡ On Fire | Complete 50% of skills |
| 🏆 Job Ready | Complete 100% of skills |

---

## 📸 Screenshots

### Login & Sign Up
![Auth Page](screenshots/1-auth.png)

### Dashboard
*Personal greeting, stats cards, and roadmap history*
![Dashboard](screenshots/2-dashboard.png)

### Career Selection Form
*Visual career grid with 8 paths and skill level selection*
![Form](screenshots/3-form.png)

### AI Loading Screen
*7 specialized agents working together in real-time*
![Loading](screenshots/4-loading.png)

### Career Roadmap Results
*Personalized timeline with skills, milestones, and progress tracking*
![Results](screenshots/5-results.png)

---

### Landing Page
- Dark themed with animated gradient orbs
- AI-Powered Career Guidance badge
- Interest, Level, and Goal selection

### Results Dashboard
- 7 tabs: Roadmap, Resources, Projects, Interview, Weekly Plan, Salary, Career Plan
- Progress tracker with animated bar
- Clickable resource links
- PDF download button

---

## 🌐 Multi-Language Support

| Language | Status |
|----------|--------|
| English | ✅ Full support |
| Urdu (اردو) | ✅ Full support |

Toggle between languages using the navbar button.

---

## 📄 PDF Export

Generated PDF includes:
- Professional header with user info
- Learning roadmap (all 3 phases)
- Recommended resources
- Project suggestions
- Page numbers and footer branding

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Naeem Ullah**

- Built for Kirothon 2025
- Powered by Groq AI + LLaMA 3.3 70B Versatile

---

<p align="center">
  <strong>Built with ❤️ by Naeem Ullah | AI Career Roadmap Agent | Kirothon 2025</strong><br>
  <em>Powered by Groq AI + LLaMA 3.3</em>
</p>
