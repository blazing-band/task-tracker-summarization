import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class KafkaSettings:
    bootstrap_servers: str


@dataclass(frozen=True, slots=True, kw_only=True)
class GigaChatSettings:
    auth_key: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Settings:
    kafka: KafkaSettings
    gigachat: GigaChatSettings


def load_settings() -> Settings:
    return Settings(
        kafka=KafkaSettings(
            bootstrap_servers=os.environ["KAFKA_BOOTSTRAP_SERVERS"],
        ),
        gigachat=GigaChatSettings(
            auth_key=os.environ["GIGACHAT_AUTH_KEY"],
        ),
    )
