# 🤖 Chiacon AI — AI Email & Use-Case Generator

> An AI-powered consulting prototype that generates personalized client outreach emails and structured AI opportunity reports — built on FastAPI, LLaMA 3.3 70B, and the Groq inference API.

---

## 📌 Overview

**Chiacon AI** is an internal prototype built for **Chiacon Consulting** to demonstrate how AI can accelerate two core consulting workflows:

1. **Client Outreach** — Generate personalized cold emails tailored to a company's industry and decision-maker role in seconds.
2. **AI Opportunity Discovery** — Describe any business problem and receive a structured breakdown of AI solutions and expected business impact.

This prototype serves as a live demo of Chiacon's AI consulting capabilities — showing prospective clients what intelligent automation looks like in practice.

---

## 🎬 Demo Description

| Tool | What You Enter | What You Get |
|---|---|---|
| **AI Email Generator** | Company, Industry, Target Role | Subject line · Email body · Signature |
| **AI Use Case Generator** | A business problem in plain English | Problem summary · 3 AI opportunities · Business impact |

---

## ✨ Features

- 🧠 **AI-generated outreach emails** personalized to company, industry, and role
- 💡 **Structured AI use-case reports** with opportunities and business impact
- 📋 **Copy-to-clipboard** with a single click
- ✅ **Frontend validation** with inline red-border feedback on empty fields
- ⏳ **Animated loading spinner** during AI generation
- 🃏 **Polished email card UI** with subject, body, and signature sections
- 🛡️ **Proper HTTP error handling** — 4xx/5xx errors surface cleanly to the user
- 🔄 **JSON fence stripping** and label-cleaning for reliable LLM output parsing

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | FastAPI + Uvicorn |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **LLM Inference** | [Groq API](https://groq.com) |
| **Model** | LLaMA 3.3 70B Versatile |
| **Configuration** | Python `dotenv` |
| **Validation** | Pydantic v2 |

---

## 🏗️ Architecture Overview

```
Browser (HTML/CSS/JS)
        │
        │  POST /generate_email
        │  POST /generate_usecase
        ▼
FastAPI Backend (main.py)
        │
        │  Groq SDK
        ▼
Groq Inference API
        │
        ▼
LLaMA 3.3 70B Versatile
```

The frontend makes direct `fetch()` calls to FastAPI endpoints. The backend constructs a structured prompt, calls the Groq API, parses and cleans the JSON response, and returns clean structured data to the browser.

---

## 📁 Project Structure

```
chiacon-ai/
│
├── main.py                  # FastAPI app — routes, prompts, LLM calls
│
├── templates/
│   └── index.html           # Frontend UI (served via Jinja2)
│
├── static/
│   ├── style.css            # Styling (dark theme, custom components)
│   └── script.js            # Frontend logic — fetch, validation, DOM updates
│
├── requirements.txt         # Python dependencies
├── .env                     # API keys (never commit this)
├── .gitignore
└── README.md
```

---

## ⚙️ Installation Guide

### Prerequisites

- Python 3.9+
- A [Groq API key](https://console.groq.com) (free tier available)

### 1. Clone the repository

```bash
git clone https://github.com/Akash090804/chiacon_intern_prototype



```

### 2. Create and activate a virtual environment

```bash
# macOS / Linux
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create a `.env` file in the project root:

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```


## 🚀 Running the Application

```bash
uvicorn main:app --reload
```

Then open your browser at:

```
http://localhost:8000
```

---

## 📡 API Documentation

### `POST /generate_email`

Generates a personalized cold outreach email for a prospective consulting client.

**Request Body**

```json
{
  "company": "Nestle",
  "industry": "FMCG",
  "role": "CFO"
}
```

**Response**

```json
{
  "subject": "Unlocking AI Potential in FMCG with Chiacon Consulting",
  "body": "Dear CFO,\n\nAs a leader in the FMCG industry...\n\nI would appreciate the chance to schedule a meeting.",
  "signature": "Emily Chen, AI Consulting Lead, Chiacon Consulting"
}
```

---

### `POST /generate_usecase`

Takes a plain-English business problem and returns a structured AI opportunity report.

**Request Body**

```json
{
  "problem": "FMCG company struggling with demand forecasting and inventory management"
}
```

**Response**

```json
{
  "problem_summary": "The company lacks accurate demand forecasting, leading to stockouts and excess inventory.",
  "opportunities": [
    {
      "title": "Predictive Demand Forecasting",
      "description": "Machine learning models trained on historical sales, seasonality, and external signals can predict demand with significantly higher accuracy than rule-based systems."
    },
    {
      "title": "Automated Inventory Optimisation",
      "description": "AI-driven replenishment systems can dynamically adjust reorder points and quantities, reducing carrying costs while preventing stockouts."
    },
    {
      "title": "Supply Chain Risk Detection",
      "description": "Anomaly detection models can flag supplier delays or demand spikes early, enabling proactive mitigation before they impact operations."
    }
  ],
  "business_impact": "Implementing these solutions can reduce stockouts by 20–30%, lower excess inventory costs by 15%, and improve overall supply chain efficiency — directly improving margins and customer satisfaction."
}
```

---




---

## 🔭 Future Improvements

- [ ] **Authentication** — Add user login so consultants can save and revisit generated content
- [ ] **Email history** — Store past generated emails per user session
- [ ] **Export to PDF** — One-click download of generated emails and use-case reports
- [ ] **Multi-model support** — Let users switch between LLaMA, Mixtral, and GPT-4o
- [ ] **CRM integration** — Push generated emails directly to HubSpot or Salesforce
- [ ] **Tone selector** — Let users choose between formal, conversational, or aggressive outreach tone
- [ ] **Use case PDF report** — Auto-generate a branded consulting proposal PDF from the use case output
- [ ] **Rate limiting** — Protect endpoints from abuse in production

---

## 👤 Author

**Akash Varshney**
**akashvarshney65025@gmail.com**

> Built to demonstrate AI-powered consulting capabilities.
> For enquiries, reach out via [GitHub Issues](https://github.com/Akash090804/chiacon_intern_prototype/issues).

---

<p align="center">
  <sub>Built with ❤️ using FastAPI · Groq · LLaMA 3.3 · Vanilla JS</sub>
</p>