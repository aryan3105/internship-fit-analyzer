import unittest

from analyzer import analyze_fit, extract_role_signals, extract_skills


class AnalyzerTests(unittest.TestCase):
    def test_extract_skills_finds_expected_items(self) -> None:
        text = "Python, FastAPI, React, FAISS, Ollama and machine learning"
        skills = extract_skills(text)
        self.assertIn("python", skills)
        self.assertIn("fastapi", skills)
        self.assertIn("react", skills)
        self.assertIn("faiss", skills)
        self.assertIn("ollama", skills)
        self.assertIn("machine-learning", skills)

    def test_extract_role_signals_detects_ai_ml_and_backend(self) -> None:
        text = "AI/ML intern building FastAPI backend services and NLP features"
        signals = extract_role_signals(text)
        self.assertIn("ai_ml", signals)
        self.assertIn("backend", signals)

    def test_analysis_returns_nonzero_score_for_overlap(self) -> None:
        candidate = "Python FastAPI React Git FAISS Ollama"
        job = "Python FastAPI Git SQL Docker"
        result = analyze_fit(candidate, job)
        self.assertGreater(result.match_score, 0)
        self.assertIn("python", result.matched_skills)
        self.assertIn("sql", result.missing_skills)


if __name__ == "__main__":
    unittest.main()
