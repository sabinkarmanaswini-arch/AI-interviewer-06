# AI-interviewer-06
# 🤖 AI Interviewer

An AI-powered interview preparation platform that helps students and job seekers practise interviews through personalized questions, interactive video or text interviews, and AI-generated feedback.

The application analyzes the user's resume and target job role to generate relevant questions, evaluate answers, and provide recommendations for improvement.

## ✨ Features

- 🔐 User signup, login, and demo access.
- 📄 Upload PDF resumes and extract text.
- 🎯 Generate 3 personalized interview questions using Groq AI.
- 🎥 Practise with an AI video interviewer.
- 💬 Text-based interview practice.
- 📊 AI-powered answer evaluation and scoring.
- 🧠 Identify missing skills and resume gaps.
- 💡 Get personalized project recommendations.
- 📁 Save and access previous interview scorecards.

## ⚙️ How It Works

1. Sign in or continue as a demo user.
2. Enter your name and target job role.
3. Upload your PDF resume.
4. Extract resume information using PyPDF.
5. Generate personalized questions using Groq AI.
6. Choose video or text interview mode.
7. Answer the interview questions.
8. Receive an AI-generated scorecard and feedback.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| Groq API | AI question generation and evaluation |
| GPT-OSS-120B | Language model |
| Beyond Presence | AI video interviewer |
| PyPDF | Resume text extraction |
| SQLite | User accounts and interview history |
| Requests | API communication |
| PBKDF2-SHA256 | Password hashing |
| Python-dotenv | API key management |
| HTML & CSS | UI styling |

## 🏗️ Project Structure

```text
AI-Interviewer/
│
├── app.py              # Main application
├── auth.py             # Authentication and database
├── auth_ui.py          # Login and signup interface
├── landing.py          # Landing page
├── utils.py            # Resume processing and utilities
├── ai_helpers.py       # Groq AI integration
├── avatar.py           # Video interviewer integration
│
├── assets/
│   └── mona-avatar.svg
│
├── tests/              # Automated tests
├── .streamlit/         # Streamlit configuration
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/sabinkarmanaswini-arch/AI-interviewer-06.git
```

**2. Navigate to the project**

```bash
cd AI-interviewer-06
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure API keys**

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
BEYOND_PRESENCE_API_KEY=your_beyond_presence_api_key
```

- [Groq API Key](https://console.groq.com/)
- [Beyond Presence](https://beyondpresence.ai/)

**5. Run the application**

```bash
streamlit run app.py
```

## 📊 Interview Scorecard

After completing the interview, users receive:

- Overall interview score out of 100.
- Individual question scores out of 10.
- AI-generated answer feedback.
- Missing points in answers.
- Resume fit percentage.
- Missing skills for the selected role.
- Recommended portfolio project.

## 🔒 Security

- API keys stored in environment variables.
- Passwords secured using PBKDF2-SHA256 hashing.
- Resume text extracted locally.
- User inputs cleaned before AI processing.

## 🔮 Future Improvements

- Additional interview questions and difficulty levels.
- Detailed performance analytics.
- Improved speech and answer analysis.
- Personalized learning recommendations.

---

## 🌐 Live Demo

### 🚀 [Try AI Interviewer – Click Here](https://monaaiinterviewer.streamlit.app/)



---

**👩‍💻 Developed by Manaswini**

[B.Tech – Metallurgical and Materials Engineering | VNIT Nagpur](https://github.com/sabinkarmanaswini-arch)
