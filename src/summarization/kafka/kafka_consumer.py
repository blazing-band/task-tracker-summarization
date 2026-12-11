import json

from confluent_kafka import Consumer, KafkaException

from summarization.dto import DailyReportDto
from summarization.gigachat_client import GigachatClient
from summarization.kafka.daily_report_producer import DailyReportProducer
from summarization.settings import Settings


class KafkaConsumer:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.consumer = Consumer(
            {
                "bootstrap.servers": settings.kafka.bootstrap_servers,
                "group.id": "daily_tasks_data",
                "enable.auto.commit": "false",
            }
        )
        self.topic = "daily_tasks_data"
        self.gigaclient = GigachatClient(settings=self.settings)

    def consume(self) -> None:
        try:
            self.consumer.subscribe([self.topic])

            while True:
                msg = self.consumer.poll(1.0)
                if msg is None:
                    continue

                if msg.error():
                    raise KafkaException(msg.error())

                message = json.loads(msg.value().decode("utf-8"))  # type: ignore[union-attr]
                tasks = DailyReportDto(**message)
                gigaclient = GigachatClient(settings=self.settings)
                message = self.gigaclient.form_daily_report(tasks)
                producer = DailyReportProducer(settings=self.settings)
                producer.send(message)
                self.consumer.commit()

        finally:
            self.consumer.close()
