import io
import os
import re
from functools import wraps

from authlib.integrations.flask_client import OAuth
from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from dotenv import load_dotenv
from pypdf import PdfReader


load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-change-before-deploying")

oauth = OAuth(app)

APP_ID_CLIENT_ID = os.getenv("APP_ID_CLIENT_ID")
APP_ID_CLIENT_SECRET = os.getenv("APP_ID_CLIENT_SECRET")
APP_ID_DISCOVERY_ENDPOINT = os.getenv("APP_ID_DISCOVERY_ENDPOINT")
REQUIRE_LOGIN = os.getenv("REQUIRE_LOGIN", "false").lower() == "true"
APP_ID_CONFIGURED = bool(
    APP_ID_CLIENT_ID and APP_ID_CLIENT_SECRET and APP_ID_DISCOVERY_ENDPOINT
)

if APP_ID_CONFIGURED:
    oauth.register(
        name="appid",
        client_id=APP_ID_CLIENT_ID,
        client_secret=APP_ID_CLIENT_SECRET,
        server_metadata_url=APP_ID_DISCOVERY_ENDPOINT,
        client_kwargs={"scope": "openid email profile"},
    )


TECH_SKILLS = {
    "python",
    "java",
    "javascript",
    "html",
    "css",
    "sql",
    "flask",
    "django",
    "react",
    "node",
    "docker",
    "git",
    "mongodb",
    "mysql",
    "machine learning",
    "data analysis",
    "excel",
    "cloud",
    "ibm watson",
}

CAREER_TRACKS = {
    "Software Developer": {"python", "java", "javascript", "sql", "git", "docker"},
    "Web Developer": {"html", "css", "javascript", "react", "node", "flask"},
    "Data Analyst": {"python", "sql", "excel", "data analysis", "machine learning"},
    "Cloud / DevOps Beginner": {"docker", "git", "cloud", "python", "sql"},
}

EXPECTED_SECTIONS = {
    "education": ["education", "degree", "university", "college"],
    "skills": ["skills", "technical skills", "technologies"],
    "projects": ["projects", "academic projects", "personal projects"],
    "experience": ["experience", "internship", "work experience"],
}


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if REQUIRE_LOGIN and "user" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


def extract_pdf_text(file_storage):
    pdf_bytes = io.BytesIO(file_storage.read())
    reader = PdfReader(pdf_bytes)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages)


def normalize_text(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def analyze_resume(text):
    normalized = normalize_text(text)
    words = re.findall(r"[a-zA-Z+#.]+", normalized)
    word_count = len(words)

    found_skills = sorted(skill for skill in TECH_SKILLS if skill in normalized)
    missing_sections = [
        section
        for section, aliases in EXPECTED_SECTIONS.items()
        if not any(alias in normalized for alias in aliases)
    ]

    suggestions = []
    if word_count < 250:
        suggestions.append("Add more detail. A project resume usually needs at least 250-500 words.")
    if len(found_skills) < 5:
        suggestions.append("Add more technical skills that match your target role.")
    if "projects" in missing_sections:
        suggestions.append("Add a Projects section with 2-3 projects, tools used, and measurable outcomes.")
    if "experience" in missing_sections:
        suggestions.append("Add internships, volunteering, freelance work, or relevant practical experience.")
    if not re.search(r"\b(email|linkedin|github|phone)\b", normalized):
        suggestions.append("Add clear contact links such as email, LinkedIn, GitHub, or phone.")

    track_scores = {
        track: len(required_skills.intersection(found_skills))
        for track, required_skills in CAREER_TRACKS.items()
    }
    recommended_track = max(track_scores, key=track_scores.get)

    score = 10
    score -= min(len(missing_sections), 4)
    score -= 2 if len(found_skills) < 4 else 0
    score -= 1 if word_count < 250 else 0
    score = max(score, 1)

    suggested_skills = sorted(
        CAREER_TRACKS[recommended_track].difference(found_skills)
    )[:5]

    return {
        "score": score,
        "word_count": word_count,
        "found_skills": found_skills,
        "missing_sections": missing_sections,
        "suggestions": suggestions or ["Good start. Improve impact by adding numbers and project outcomes."],
        "recommended_track": recommended_track,
        "suggested_skills": suggested_skills,
    }


@app.route("/")
@login_required
def index():
    watson_config = {
        "integration_id": os.getenv("WATSON_INTEGRATION_ID", ""),
        "region": os.getenv("WATSON_REGION", ""),
        "service_instance_id": os.getenv("WATSON_SERVICE_INSTANCE_ID", ""),
    }
    return render_template(
        "index.html",
        user=session.get("user"),
        require_login=REQUIRE_LOGIN,
        watson_config=watson_config,
    )


@app.route("/analyze", methods=["POST"])
@login_required
def analyze():
    resume_text = request.form.get("resume_text", "").strip()
    resume_file = request.files.get("resume_file")

    if resume_file and resume_file.filename:
        if not resume_file.filename.lower().endswith(".pdf"):
            return jsonify({"error": "Please upload a PDF file."}), 400
        resume_text = extract_pdf_text(resume_file)

    if not resume_text:
        return jsonify({"error": "Upload a PDF or paste resume text first."}), 400

    return jsonify(analyze_resume(resume_text))


@app.route("/login")
def login():
    if not APP_ID_CONFIGURED:
        return "App ID is not configured. Add credentials to your environment.", 500
    redirect_uri = url_for("auth_callback", _external=True)
    return oauth.appid.authorize_redirect(redirect_uri)


@app.route("/auth/callback")
def auth_callback():
    token = oauth.appid.authorize_access_token()
    user_info = oauth.appid.userinfo(token=token)
    session["user"] = {
        "name": user_info.get("name") or user_info.get("email") or "User",
        "email": user_info.get("email"),
    }
    return redirect(url_for("index"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5001)), debug=True)
