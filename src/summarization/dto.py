from enum import StrEnum

from pydantic import BaseModel


class TaskStatus(StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


class TaskDto(BaseModel):
    name: str
    text: str
    status: TaskStatus
    timestamp: str


class DailyReportDto(BaseModel):
    user_email: str
    tasks: list[TaskDto]


class SummaryDto(BaseModel):
    user_email: str
    summary: str
