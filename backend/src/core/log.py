import logging
import logging.config
from dataclasses import dataclass
from pathlib import Path


@dataclass
class LoggingConfig:
    level: str = 'INFO'
    format: str = '[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
    log_to_file: bool = False
    file_path: str = 'app.log'


def setup_logging(config):
    handlers = {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "default",
        }
    }

    if config.log_to_file:
        Path(config.file_path).parent.mkdir(parents=True, exist_ok=True)

        handlers["file"] = {
            "class": "logging.FileHandler",
            "filename": config.file_path,
            "formatter": "default",
        }

    logging.config.dictConfig({
        "version": 1,
        "disable_existing_loggers": False,

        "formatters": {
            "default": {
                "format": config.format
            }
        },

        "handlers": handlers,

        "root": {
            "level": config.level,
            "handlers": list(handlers.keys()),
        }
    })


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)


log_config = LoggingConfig()


setup_logging(log_config)
