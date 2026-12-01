import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class KafkaSettings:
    bootstrap_servers: str


@dataclass(frozen=True, slots=True, kw_only=True)
class GigaChatSettings:
    auth_key: str
    scope: str
    model: str
    oauth_url: str
    api_url: str
    verify_ssl: bool
    timeout: float


@dataclass(frozen=True, slots=True, kw_only=True)
class Settings:
    kafka: KafkaSettings
    gigachat: GigaChatSettings


def _bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


def load_settings() -> Settings:
    return Settings(
        kafka=KafkaSettings(
            bootstrap_servers=os.environ["KAFKA_BOOTSTRAP_SERVERS"],
        ),
        gigachat=GigaChatSettings(
            auth_key=os.environ["GIGACHAT_AUTH_KEY"],
            scope=os.getenv("GIGACHAT_SCOPE", "GIGACHAT_API_PERS"),
            model=os.getenv("GIGACHAT_MODEL", "GigaChat-2-Max"),
            oauth_url=os.getenv(
                "GIGACHAT_OAUTH_URL",
                "https://ngw.devices.sberbank.ru:9443/api/v2/oauth",
            ),
            api_url=os.getenv(
                "GIGACHAT_API_URL",
                "https://gigachat.devices.sberbank.ru/api/v1/chat/completions",
            ),
            verify_ssl=_bool(os.getenv("GIGACHAT_VERIFY_SSL", "false")),
            timeout=float(os.getenv("GIGACHAT_TIMEOUT", "60")),
        ),
    )
