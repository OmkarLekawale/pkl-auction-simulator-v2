import logging
import os
from pathlib import Path


LOG_PATH = Path(__file__).resolve().parents[2] / "logging" / "log.log"
_HANDLER_MARKER = "_auction_sim_logging_handler"


def _resolve_level(level: int | str | None, default: int) -> int:
    if level is None:
        return default
    if isinstance(level, int):
        return level

    resolved_level = getattr(logging, level.upper(), None)
    if not isinstance(resolved_level, int):
        raise ValueError(f"Unknown logging level: {level}")
    return resolved_level


def setup_config(
    console_level: int | str | None = None,
    file_level: int | str | None = None,
) -> logging.Logger:
    """Set up concise console logs and detailed, persistent file logs."""
    console_default = os.getenv(
        "AUCTION_SIM_CONSOLE_LOG_LEVEL",
        os.getenv("AUCTION_SIM_LOG_LEVEL", "INFO"),
    )
    file_default = os.getenv("AUCTION_SIM_FILE_LOG_LEVEL", "DEBUG")
    console_level = _resolve_level(console_level, _resolve_level(console_default, logging.INFO))
    file_level = _resolve_level(file_level, _resolve_level(file_default, logging.DEBUG))

    root_logger = logging.getLogger()
    root_logger.setLevel(min(console_level, file_level))

    handlers = {
        getattr(handler, _HANDLER_MARKER, None): handler
        for handler in root_logger.handlers
        if getattr(handler, _HANDLER_MARKER, None) is not None
    }

    console_handler = handlers.get("console")
    if console_handler is None:
        console_handler = logging.StreamHandler()
        setattr(console_handler, _HANDLER_MARKER, "console")
        root_logger.addHandler(console_handler)
    console_handler.setLevel(console_level)
    console_handler.setFormatter(logging.Formatter("%(levelname)s - %(name)s - %(message)s"))

    file_handler = handlers.get("file")
    if file_handler is None:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(LOG_PATH, mode="a", encoding="utf-8")
        setattr(file_handler, _HANDLER_MARKER, "file")
        root_logger.addHandler(file_handler)
    file_handler.setLevel(file_level)
    file_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s %(levelname)s - %(name)s - %(module)s.%(funcName)s:%(lineno)d - %(message)s"
        )
    )

    return root_logger


def configure_logging(level: int | str | None = None) -> logging.Logger:
    """Compatibility wrapper used by the existing application entry points."""
    return setup_config(console_level=level)