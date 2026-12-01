import logging

from gigachat import GigaChat

from summarization.dto import DailyReportDto, SummaryDto
from summarization.settings import Settings

logger = logging.getLogger(__name__)


class GigachatClient:
    """HTTP client for GigaChat API."""

    def __init__(self, settings: Settings) -> None:
        self.giga = GigaChat(
            credentials=settings.gigachat.auth_key,
            base_url="https://api.giga.chat/v1",
            verify_ssl_certs=False,
        )

    def form_daily_report(self, tasks_report: DailyReportDto) -> SummaryDto:
        prompt = self._form_daily_report_promt(tasks_report)
        chat = self.giga.chat(prompt)
        summary = chat.choices[0].message.content
        return SummaryDto(user_email=tasks_report.user_email, summary=summary)

    def _form_daily_report_promt(self, tasks_report: DailyReportDto) -> str:
        prompt = f"""
            Your task is to prepare a report on the tasks assigned for the previous day.
             Indicate which tasks were completed and which were not
              Include a motivating message at the end.
              {tasks_report.tasks!s}
        """
        return prompt
