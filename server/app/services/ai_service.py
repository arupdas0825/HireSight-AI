from app.services.ats_service import assess


class AIService:
    @staticmethod
    async def analyze(resume_text: str, job_description: str):
        result = assess(resume_text, job_description)
        return dict(result, strengths=result["strong_sections"], weaknesses=result["weak_sections"])
