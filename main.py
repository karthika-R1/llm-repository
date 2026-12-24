from pypdf import PdfReader
from io import BytesIO
from fastapi import FastAPI, UploadFile, File, HTTPException, Form

app = FastAPI()

SKILLS_LIST = [
    "Python", "Python pandas", "SQL", "Excel",
    "Power BI", "Tableau", "Machine Learning",
    "Data cleaning", "A/B testing", "Data analysis",
    "Flask", "FastAPI", "Git", "Dashboard design",
    "Stakeholder reporting", "Business analysis",
    "Data validation", "KPI tracking"
]

HEADINGS = [
    "PERSONAL STATEMENT", "WORK EXPERIENCE", "EDUCATION",
    "SKILLS", "CORE SKILLS", "PROJECTS", "CERTIFICATIONS", "LANGUAGES"
]

@app.get("/")
def home():
    return {"message": "Resume Screening API is running"}


def get_section(text, heading_name):
    """Grabs all lines under a heading until the next heading starts."""
    result_lines = []
    found_heading = False

    for line in text.splitlines():
        clean = line.strip()
        if clean == "":
            continue

        if clean.upper() == heading_name:
            found_heading = True
            continue

        if found_heading and clean.upper() in HEADINGS:
            break

        if found_heading:
            result_lines.append(clean)

    return "\n".join(result_lines)


def find_email(text):
    """Finds the first word with '@' and '.' in it."""
    for word in text.split():
        if "@" in word and "." in word:
            return word.strip(",.()")
    return None


def parse_resume(text):

    lines = []
    for line in text.splitlines():
        if line.strip() != "":
            lines.append(line.strip())

    name = lines[0] if len(lines) > 0 else None
    email = find_email(text)

    found_skills = []
    for skill in SKILLS_LIST:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    summary = get_section(text, "PERSONAL STATEMENT")
    exp_text = get_section(text, "WORK EXPERIENCE")
    edu_text = get_section(text, "EDUCATION")
    cert_text = get_section(text, "CERTIFICATIONS")
    proj_text = get_section(text, "PROJECTS")

    experience = []
    for line in exp_text.splitlines():
        line = line.replace("·", "|")
        if "|" in line:
            parts = line.split("|")
            experience.append({
                "role": parts[0].strip(),
                "details": parts[1].strip()
            })

    education = []
    for line in edu_text.splitlines():
        line = line.replace("·", "|")
        if "|" in line:
            parts = line.split("|")
            education.append({
                "degree": parts[0].strip(),
                "details": parts[1].strip()
            })

    certifications = cert_text.splitlines() if cert_text else []

    return {
        "candidate": {"name": name, "email": email},
        "summary": summary if summary else None,
        "skills": found_skills,
        "experience": experience,
        "education": education,
        "certifications": certifications,
        "projects": proj_text if proj_text else None
    }

@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files supported")

    content = await file.read()

    try:
        reader = PdfReader(BytesIO(content))
        text = ""

        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

    except Exception:
        raise HTTPException(status_code=422, detail="Unable to process PDF")

    if not text.strip():
        raise HTTPException(status_code=422, detail="No readable text")

    resume = parse_resume(text)

    required = [
        skill for skill in SKILLS_LIST
        if skill.lower() in job_description.lower()
    ]

    if not required:
        raise HTTPException(
            status_code=400,
            detail="No supported skills found in job description"
        )

    matched = [
        skill for skill in required
        if skill.lower() in text.lower()
    ]

    missing = [
        skill for skill in required
        if skill not in matched
    ]

    score = round(len(matched) / len(required) * 100)

    return {
        "structured_resume": resume,
        "score": score,
        "matched_skills": matched,
        "missing_skills": missing,
        "reasoning": f"Matched {len(matched)} out of {len(required)} required skills."
    }