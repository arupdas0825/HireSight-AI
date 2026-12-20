from fastapi import APIRouter
from pydantic import BaseModel, Field
from app.services.career_service import CareerService

router = APIRouter()

class ATSRequest(BaseModel):
    resume_text: str = Field(min_length=1, max_length=50000)
    job_description: str = Field(min_length=1, max_length=50000)

@router.post("/")
async def analyze_ats(request: ATSRequest):
    data = await CareerService.analyze_ats(request.resume_text, request.job_description)
    return {"success": True, "data": data}
