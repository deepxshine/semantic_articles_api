# logger_config.py
import logging
import logging.config

LOG_COLORS = {
	"DEBUG": "\033[36m",
	"INFO": "\033[32m",
	"WARNING": "\033[33m",
	"ERROR": "\033[31m",
	"CRITICAL": "\033[41m",
}
RESET_COLOR = "\033[0m"
LEVEL_WIDTH = 8


class ColoredFormatter(logging.Formatter):
	def format(self, record):
		# выравниваем уровень по ширине
		levelname = record.levelname.ljust(LEVEL_WIDTH)
		if record.levelname.strip() in LOG_COLORS:
			color = LOG_COLORS[record.levelname.strip()]
			levelname = f"{color}{levelname}{RESET_COLOR}"
		record.levelname = levelname
		return super().format(record)


def setup_logging():
	LOGGING_CONFIG = {
		"version": 1,
		"disable_existing_loggers": False,
		"formatters": {
			"colored": {
				"()": ColoredFormatter,
				"format": (
					"%(asctime)s | %(levelname)s | %(message)s | "
					"File %(pathname)s:%(lineno)d | [%(name)s]"
				),
				"datefmt": "%Y-%m-%d %H:%M:%S",
			},
		},
		"handlers": {
			"console": {
				"class": "logging.StreamHandler",
				"formatter": "colored",
				"level": "DEBUG",
			},
		},
		"loggers": {
			"my_app": {
				"handlers": ["console"], "level": "DEBUG", "propagate": False
			},
			"uvicorn": {
				"handlers": ["console"], "level": "INFO", "propagate": False
			},
			"uvicorn.access": {
				"handlers": ["console"], "level": "INFO", "propagate": False
			},
			"uvicorn.error": {
				"handlers": ["console"], "level": "INFO", "propagate": False
			},
			"fastapi": {
				"handlers": ["console"], "level": "INFO", "propagate": False
			},
			"starlette": {
				"handlers": ["console"], "level": "INFO", "propagate": False
			},
			"httpx": {"handlers": [], "level": "WARNING", "propagate": False},
			"httpcore": {
				"handlers": [], "level": "WARNING", "propagate": False
			},
			"urllib3": {
				"handlers": [], "level": "WARNING", "propagate": False
			},
			"sentence_transformers": {
				"handlers": [], "level": "WARNING", "propagate": False
			},
		},
		"root": {"handlers": ["console"], "level": "DEBUG"},
	}

	logging.config.dictConfig(LOGGING_CONFIG)
	return logging.getLogger("my_app")


logger = setup_logging()
