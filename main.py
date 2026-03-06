from fastapi import FastAPI, Request, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import os
import re
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
import json

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


class EmailRequest(BaseModel):
    company:  str = Field(..., min_length=1)
    industry: str = Field(..., min_length=1)
    role:     str = Field(..., min_length=1)


class UsecaseRequest(BaseModel):
    problem: str = Field(..., min_length=5)


app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


def clean_label(text: str, *labels: str) -> str:
    """Strip leading LABEL: prefixes the LLM sometimes injects into values."""
    t = text.strip()
    for label in labels:
        pattern = rf"^{re.escape(label)}\s*[:\-]?\s*"
        t = re.sub(pattern, "", t, flags=re.IGNORECASE).strip()
    return t


@app.post("/generate_email")
def generate_email(request: EmailRequest):

    if not request.company.strip() or not request.industry.strip() or not request.role.strip():
        raise HTTPException(status_code=400, detail="All fields are required.")

    prompt = f"""You are a professional email writer for Chiacon Consulting's AI consulting services.
Write an outreach email to a potential client.

Return ONLY valid JSON — no markdown fences, no extra text — exactly in this shape:
{{
  "subject": "...",
  "body": "...",
  "signature": "..."
}}

Rules:
- "subject": the email subject line only (no "Subject:" prefix)
- "body": 3-4 concise persuasive paragraphs separated by \\n\\n (no "Body:" prefix)
- "signature": name, title, and company on one line (no "Signature:" prefix)
- Under 250 words total
- Professional consulting tone
- Mention one AI opportunity specific to the industry
- End with a meeting request

Client:
  Company:  {request.company}
  Industry: {request.industry}
  Role:     {request.role}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        raw = response.choices[0].message.content.strip()

        # ── Strip markdown code fences if present ──────────────────────────
        raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.IGNORECASE)
        raw = re.sub(r"\s*```$", "", raw).strip()

        subject = body = signature = ""

        # ── Try JSON first ──────────────────────────────────────────────────
        try:
            parsed    = json.loads(raw)
            subject   = clean_label(parsed.get("subject",   ""), "subject")
            body      = clean_label(parsed.get("body",      ""), "body")
            signature = clean_label(parsed.get("signature", ""), "signature")

        except json.JSONDecodeError:
            # ── Fallback: plain-text SUBJECT / BODY / SIGNATURE parsing ────
            try:
                subject   = clean_label(raw.split("SUBJECT:")[1].split("BODY:")[0],   "subject")
                body      = clean_label(raw.split("BODY:")[1].split("SIGNATURE:")[0], "body")
                signature = clean_label(raw.split("SIGNATURE:")[1],                   "signature")
            except Exception:
                body = raw   # last resort: show whatever came back

        return {
            "subject":   subject,
            "body":      body,
            "signature": signature,
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating email: {str(e)}")


@app.post("/generate_usecase")
def generate_usecase(request: UsecaseRequest):

    if not request.problem.strip():
        raise HTTPException(status_code=400, detail="Problem description is required.")

    prompt = f"""You are an AI strategy consultant at Chiacon Consulting.
A client has described a business problem. Analyse it and respond ONLY with valid JSON — no markdown fences, no extra text — exactly in this shape:

{{
  "problem_summary": "One concise sentence restating the core problem.",
  "opportunities": [
    {{
      "title": "Short opportunity title",
      "description": "2-3 sentence explanation of the AI solution and how it addresses the problem."
    }},
    {{
      "title": "Short opportunity title",
      "description": "2-3 sentence explanation."
    }},
    {{
      "title": "Short opportunity title",
      "description": "2-3 sentence explanation."
    }}
  ],
  "business_impact": "2-3 sentences describing the measurable business outcomes the client can expect."
}}


Rules:
- Always return 2-3 opportunities
- Be specific to the problem described — avoid generic AI buzzwords
- Keep language clear, professional, and consulting-grade
- No labels or prefixes inside the values

Business Problem:
{request.problem}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        raw = response.choices[0].message.content.strip()

        # Strip markdown fences
        raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.IGNORECASE)
        raw = re.sub(r"\s*```$", "", raw).strip()

        try:
            parsed = json.loads(raw)
            return {
                "problem_summary": parsed.get("problem_summary", ""),
                "opportunities":   parsed.get("opportunities",   []),
                "business_impact": parsed.get("business_impact", ""),
            }
        except json.JSONDecodeError:
            raise HTTPException(status_code=500, detail="AI returned an unexpected format. Please try again.")

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating use case: {str(e)}")