from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path


SKILL_ALIASES: dict[str, tuple[str, ...]] = {
    "python": ("python",),
    "javascript": ("javascript", "js"),
    "react": ("react", "react.js", "reactjs"),
    "fastapi": ("fastapi",),
    "flask": ("flask",),
    "nodejs": ("node", "nodejs", "node.js"),
    "sql": ("sql", "postgresql", "mysql", "sqlite"),
    "git": ("git", "github", "gitlab"),
    "docker": ("docker",),
    "faiss": ("faiss",),
    "ollama": ("ollama",),
    "langchain": ("langchain",),
    "numpy": ("numpy",),
    "pandas": ("pandas",),
    "scikit-learn": ("scikit-learn", "sklearn"),
    "tensorflow": ("tensorflow",),
    "pytorch": ("pytorch",),
    "nlp": ("nlp", "natural language processing"),
    "llm": ("llm", "llms", "large language model", "large language models"),
    "rag": ("rag", "retrieval augmented generation", "retrieval-augmented generation"),
    "computer-vision": ("computer vision", "opencv"),
    "rest-api": ("rest api", "rest apis", "api development"),
    "html": ("html",),
    "css": ("css",),
    "machine-learning": ("machine learning", "ml"),
    "data-analysis": ("data analysis", "data analytics"),
}

ROLE_SIGNALS: dict[str, tuple[str, ...]] = {
    "ai_ml": ("machine learning", "deep learning", "llm", "nlp", "computer vision", "ai/ml"),
    "data": ("data science", "data analysis", "analytics", "data pipeline"),
    "backend": ("backend", "api", "fastapi", "flask", "node"),
    "frontend": ("frontend", "react", "ui", "vite"),
    "software": ("software engineer", "software development", "full stack", "full-stack"),
}


@dataclass
class AnalysisResult:
    match_score: int
    role_signals: list[str]
    matched_skills: list[str]
    missing_skills: list[str]
    resume_headline: str
    outreach_intro: str
    learning_plan: list[str]


def normalize_text(text: str) -> str:
    lowered = text.lower()
    return re.sub(r"\s+", " ", lowered).strip()


def extract_skills(text: str) -> set[str]:
    normalized = normalize_text(text)
    found: set[str] = set()

    for canonical, aliases in SKILL_ALIASES.items():
        if any(alias in normalized for alias in aliases):
            found.add(canonical)

    return found


def extract_role_signals(text: str) -> list[str]:
    normalized = normalize_text(text)
    signals: list[str] = []

    for role, aliases in ROLE_SIGNALS.items():
        if any(alias in normalized for alias in aliases):
            signals.append(role)

    return signals


def score_match(candidate_skills: set[str], job_skills: set[str]) -> int:
    if not job_skills:
        return 0

    overlap = len(candidate_skills & job_skills)
    ratio = overlap / len(job_skills)
    return round(ratio * 100)


def build_resume_headline(role_signals: list[str], candidate_skills: set[str]) -> str:
    role_label = "AI/ML and Software"
    if "ai_ml" in role_signals and "backend" in role_signals:
        role_label = "AI/ML and Backend"
    elif "ai_ml" in role_signals:
        role_label = "AI/ML"
    elif "data" in role_signals:
        role_label = "Data Science"
    elif "backend" in role_signals:
        role_label = "Backend Development"

    anchor_skills = [skill for skill in ("python", "fastapi", "react", "faiss", "ollama") if skill in candidate_skills]
    skill_text = ", ".join(anchor_skills[:3]) if anchor_skills else "practical project experience"
    return f"6th semester CSE (AI/ML) student interested in {role_label} internships with hands-on experience in {skill_text}."


def build_outreach_intro(role_signals: list[str], matched_skills: list[str]) -> str:
    area = "AI/ML"
    if "backend" in role_signals and "ai_ml" in role_signals:
        area = "AI/ML and backend engineering"
    elif "data" in role_signals:
        area = "data science"
    elif "backend" in role_signals:
        area = "backend development"

    skills_text = ", ".join(matched_skills[:5]) if matched_skills else "Python and project work"
    return (
        f"I am a 6th semester B.Tech CSE (AI/ML) student from Nagpur, Maharashtra, "
        f"and I am interested in internships in {area}. "
        f"My recent projects involved {skills_text}, and I would be excited to contribute while learning from your team."
    )


def build_learning_plan(missing_skills: list[str]) -> list[str]:
    if not missing_skills:
        return [
            "Revise your strongest project and prepare to explain architecture, API flow, and design choices.",
            "Practice 2-3 technical interview questions around Python, APIs, and machine learning fundamentals.",
            "Customize your resume summary for each application before applying.",
        ]

    top_gaps = missing_skills[:3]
    return [
        f"Spend 3-4 days building mini-examples for: {', '.join(top_gaps)}.",
        "Update one project README with clearer setup, features, and screenshots or sample output.",
        "Add one targeted application note showing how your project experience maps to the internship role.",
    ]


def analyze_fit(candidate_text: str, job_text: str) -> AnalysisResult:
    candidate_skills = extract_skills(candidate_text)
    job_skills = extract_skills(job_text)
    matched_skills = sorted(candidate_skills & job_skills)
    missing_skills = sorted(job_skills - candidate_skills)
    role_signals = extract_role_signals(job_text)
    score = score_match(candidate_skills, job_skills)

    return AnalysisResult(
        match_score=score,
        role_signals=role_signals,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        resume_headline=build_resume_headline(role_signals, candidate_skills),
        outreach_intro=build_outreach_intro(role_signals, matched_skills),
        learning_plan=build_learning_plan(missing_skills),
    )


def read_text_file(path_str: str) -> str:
    path = Path(path_str)
    return path.read_text(encoding="utf-8")


def render_result(result: AnalysisResult) -> str:
    lines = [
        f"Overall Match Score: {result.match_score}/100",
        f"Role Signals: {', '.join(result.role_signals) if result.role_signals else 'none'}",
        f"Matched Skills: {', '.join(result.matched_skills) if result.matched_skills else 'none'}",
        f"Missing Skills: {', '.join(result.missing_skills) if result.missing_skills else 'none'}",
        "",
        "Resume Headline:",
        result.resume_headline,
        "",
        "Outreach Intro:",
        result.outreach_intro,
        "",
        "Short Learning Plan:",
    ]

    lines.extend(f"- {step}" for step in result.learning_plan)
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Usage: python analyzer.py <candidate_profile.txt> <job_description.txt>")
        return 1

    candidate_text = read_text_file(argv[1])
    job_text = read_text_file(argv[2])
    result = analyze_fit(candidate_text, job_text)
    print(render_result(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

