from dataclasses import dataclass
from pydantic import BaseModel


class TaskDto(BaseModel):
    name: str
    text: str
    status: str
    timestamp: str


class DailyReportDto(BaseModel):
    user_email: str
    tasks: list[TaskDto]


class SummaryDto(BaseModel):
    user_email: str
    summary: str
