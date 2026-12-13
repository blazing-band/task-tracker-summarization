import json
from dataclasses import asdict

from confluent_kafka import Producer

from summarization.dto import SummaryDto
from summarization.settings import Settings


class DailyReportProducer:
    def __init__(self, settings: Settings) -> None:
        self.producer = Producer({"bootstrap.servers": settings.kafka.bootstrap_servers})
        self.topic = "daily_tasks_report"

    def send(self, summary: SummaryDto) -> None:
        self.producer.produce(
            self.topic,
            value=json.dumps(asdict(summary)).encode(),
        )
