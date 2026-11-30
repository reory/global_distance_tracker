import functools
import sys

from loguru import logger


def initialise_logging():
    """Call this once at the start of the app."""

    logger.remove()

    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> |"
        "<level>{level: <8}</level> |"
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> -"
        "<level>{message}</level>",
        level="INFO",
    )

    logger.add(
        "app_logs/global_distance_tracker_{time}.log",
        rotation="5 MB",
        retention="10 days",
        compression="zip",
        level="DEBUG",
    )


def get_logger(name):
    """Return a configured logger instance for the given name."""

    return logger.bind(name=name)


def log_execution(func):
    """Logs the start and completion of a function."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        """Wrap a function with debug logging."""

        logger.debug(f"Calling: {func.__name__}")
        result = func(*args, **kwargs)
        logger.debug(f"Completed: {func.__name__}")
        return result

    return wrapper


catch_logger = logger.catch
