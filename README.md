# Internship Fit Analyzer

A lightweight Python project that helps students compare their profile against internship job descriptions.

It extracts role-relevant skills, scores how well the profile matches the internship, and generates:

- matched skills
- missing skills
- fit score
- resume headline
- custom outreach intro
- short learning plan

## Why this project is useful

Freshers often struggle to understand whether they are a strong fit for a role and what to improve before applying. This tool makes that process faster and more structured.

## Features

- Skill extraction for AI/ML, data, backend, frontend, and software roles
- Alias-based normalization for common skill names
- Match scoring between a candidate profile and a job description
- Application-ready summary output
- Sample candidate and job description files
- Basic unit tests

## Project Structure

```text
internship-fit-analyzer/
├── analyzer.py
├── examples/
│   ├── sample_candidate_profile.txt
│   └── sample_job_description.txt
└── tests/
    └── test_analyzer.py
```

## Run locally

```bash
python analyzer.py examples/sample_candidate_profile.txt examples/sample_job_description.txt
```

## Example output

```text
Overall Match Score: 78/100
Role Signals: ai_ml, backend
Matched Skills: fastapi, faiss, git, javascript, ollama, python, react
Missing Skills: docker, pytorch, sql
```

## Portfolio value

This is a good GitHub project for a fresher because it demonstrates:

- Python programming
- basic NLP-style text processing
- problem solving around real student workflows
- clean project structure and testing

## Ideas for future improvement

- Add a web UI with Streamlit or React
- Export results to JSON or PDF
- Support multiple job descriptions in one run
- Add smarter weighting for domain-specific roles

