import logging
from functools import cached_property, lru_cache
from pathlib import Path
from typing import Any, Literal

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(case_sensitive=True)

    PROJECT_NAME: str = "Generic Handler Scaffold"
    DOCS_ENABLED: bool = True
    APP_HOST: str = "127.0.0.1"
    APP_PORT: int = 8000
    APP_VERSION: str = "dev"  # injected via env through image built

    LOG_LEVEL: int = logging.INFO
    LOG_FORMAT: Literal["str", "json"] = "str"
    TRUSTED_PROXY_IPS: list[str] = [
        "127.0.0.1",
        "10.0.0.0/8",
        "172.16.0.0/12",
        "192.168.0.0/16",
    ]

    FRONTEND_PATH: Path = Path("webui")
    ASSETS_URL: str = "/assets"

    @cached_property
    def ASSETS_PATH(self) -> Path:
        return self.FRONTEND_PATH / "assets"

    @field_validator("LOG_LEVEL", mode="before")
    @classmethod
    def validate_log_level(cls, value: Any) -> int:
        """LOG_LEVEL pre-validator, turn str into logging level int"""
        if isinstance(value, int):
            return value
        if isinstance(value, str):
            if value.isdigit():
                return int(value)
            key = value.strip().upper()
            if key in (mappings := logging.getLevelNamesMapping()):
                return mappings[key]
            raise ValueError(f"LOG_LEVEL must match logging level names: {', '.join(reversed(mappings.keys()))}")
        raise ValueError("LOG_LEVEL must be str or int")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
