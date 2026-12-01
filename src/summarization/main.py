from summarization.kafka.kafka_consumer import KafkaConsumer
from summarization.settings import load_settings

if __name__ == "__main__":
    settings = load_settings()
    consumer = KafkaConsumer(settings)
    consumer.consume()
