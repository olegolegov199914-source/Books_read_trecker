import logging

from app.config import settings


def setup_logging() -> None:
    logging.basicConfig(
        level=settings.LOG_LEVEL,
        format="%(asctime)s | %(levelname)-5s | %(name)s | %(message)s",
    )


logger = logging.getLogger("book_tracker")