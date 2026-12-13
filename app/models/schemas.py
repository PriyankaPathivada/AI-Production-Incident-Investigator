## Step2: Here we define basemodel using pydantic and fastapi backend code is written on main.py file

from pydantic import BaseModel, Field


class IncidentRequest(BaseModel):
    question: str = Field(min_length=1)
    logs: str = Field(min_length=1)


class IncidentResponse(BaseModel):
    question: str
    total_logs: int
    error_count: int
    warning_count: int
    affected_services: list[str]
    similar_incidents: list[dict]
    report: str