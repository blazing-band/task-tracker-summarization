from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class TaskDto:
    name: str
    text: str
    status: str
    timestamp: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DailyReportDto:
    user_email: str
    tasks: list[TaskDto]


@dataclass(frozen=True, slots=True, kw_only=True)
class SummaryDto:
    user_email: str
    summary: str
