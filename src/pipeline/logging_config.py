import time
import json
import logging

from pathlib import Path


class JsonFormater(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return json.dumps(
            {
                "ts": round(time.time(), 3),
                "level": record.levelname,
                "msg": record.getMessage(),
                "logger": record.name,
            }
        )


def get_logger(
    name: str = "pipeline", log_path: str | Path = "logs/pipeline.log"
) -> logging.Logger:
    log = logging.getLogger(name)
    log.setLevel(logging.INFO)

    if log.handlers:
        return logger

    Path(log_path).parent.mkdir(parents=True, exist_ok=True)

    fh = logging.FileHandler(log_path)
    fh.setFormatter(JsonFormater())
    log.addHandler(fh)
    return log
