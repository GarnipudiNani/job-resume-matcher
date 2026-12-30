from google import genai
from google.genai import types
from google.genai.errors import ClientError
from pydantic import BaseModel

from app.core.config import settings


class ResumeMatchReport(BaseModel):
    match_percentage: int
    matched_skills: list[str]
    missing_skills: list[str]
    summary: str


def evaluate_resume_with_llm(
    resume_text: str,
    job_description: str,
) -> ResumeMatchReport:
    client = genai.Client(api_key=settings.gemini_api_key)
    prompt = (
        "Compare this resume with the job description and return "
        "a structured resume match report.\n\n"
        f"RESUME:\n{resume_text}\n\n"
        f"JOB DESCRIPTION:\n{job_description}"
    )
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=ResumeMatchReport,
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=config,
        )
    except ClientError as exc:
        if exc.code != 404:
            raise
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
            config=config,
        )

    if isinstance(response.parsed, ResumeMatchReport):
        return response.parsed
    return ResumeMatchReport.model_validate(response.parsed)
