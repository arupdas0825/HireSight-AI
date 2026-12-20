"""Local, deterministic lexical coverage. No claims about hiring outcomes."""
import re

STOP = set("a an the for in and or with we you your of to is are our as on at be will have skills experience required years looking must work using knowledge strong".split())


def terms(text):
    return {word for word in re.findall(r"[\w]+(?:[.-]\w+)*(?:\+\+|#)?", text.casefold())
            if word not in STOP and not word.isdecimal() and len(word) <= 64}


def assess(resume, description):
    required = terms(description)
    found = terms(resume)
    matches = sorted(required & found)
    missing = sorted(required - found)
    score = round(100 * len(matches) / len(required)) if required else 0
    issues = []
    if not found:
        issues.append("No readable resume terms.")
    if not required:
        issues.append("Provide a job description with meaningful terms.")
    return {
        "method": "unique job term coverage (%)",
        "score": score,
        "ats_friendly": bool(required and found and score >= 70),
        "keywords_detected": matches,
        "missing_keywords": missing,
        "formatting_issues": issues,
        "weak_sections": ["Missing terms: " + ", ".join(missing[:10])] if missing else [],
        "strong_sections": ["Matched terms: " + ", ".join(matches[:10])] if matches else [],
        "impact_recommendations": ["Add evidence for relevant missing skills only if accurate."] if missing else [],
        "before_vs_after": [],
        "summary": f"Matched {len(matches)} of {len(required)} unique job terms. Plain text only. Layout and hiring likelihood are not assessed.",
    }


class ATSService:
    @staticmethod
    async def validate(resume_text: str, job_description: str = ""):
        return assess(resume_text, job_description)
