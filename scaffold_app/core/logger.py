import json
import logging
import logging.config
from datetime import UTC, datetime
from typing import Any

from scaffold_app.core.config import settings
from scaffold_app.core.context import request_id_var, user_id_var

_LOG_RECORD_DEFAULT_KEYS = frozenset(logging.makeLogRecord({}).__dict__.keys())
_CONTEXT_VARS: dict[str, Any] = {
    "request_id": request_id_var,
    "user_id": user_id_var,
}


class JsonFormatter(logging.Formatter):
    """
    Production-ready JSON log formatter.

    Design principles:
    - Structured (dict first, JSON later)
    - Logging-native (LogRecord driven)
    - Extensible via `extra`
    """

    def format(self, record: logging.LogRecord) -> str:
        log: dict[str, Any] = {
            "timestamp": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "process": record.process,
            "thread": record.threadName,
            "module": record.module,
            "function": record.funcName,
            "file": record.filename,
            "line": record.lineno,
            "message": record.getMessage(),
        }

        for key, context_var in _CONTEXT_VARS.items():
            if value := context_var.get():
                log[key] = value

        if record.exc_info:
            exc_type, exc_value, _ = record.exc_info
            log["exception"] = {
                "type": exc_type.__name__ if exc_type else None,
                "message": str(exc_value) if exc_value else None,
                "stacktrace": self.formatException(record.exc_info),
            }
        # support `extra={}`
        for key, value in record.__dict__.items():
            if key.startswith("_") or key in log or key in _LOG_RECORD_DEFAULT_KEYS:
                continue
            log[key] = value

        return json.dumps(log, ensure_ascii=False)


STR_FORMATTER = (
    "{asctime} | {levelname:^8} | {process} | {threadName} | {name} | {funcName} | {filename}:{lineno} | {message}"
)


def setup_logger() -> None:
    logging.config.dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "str": {
                    "format": STR_FORMATTER,
                    "style": "{",
                },
                "json": {
                    "()": JsonFormatter,
                },
            },
            "handlers": {
                "str": {
                    "class": "logging.StreamHandler",
                    "formatter": "str",
                },
                "json": {
                    "class": "logging.StreamHandler",
                    "formatter": "json",
                },
            },
            "loggers": {
                "scaffold_app": {
                    "handlers": [settings.LOG_FORMAT],
                    "level": settings.LOG_LEVEL,
                },
            },
        }
    )
