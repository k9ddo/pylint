"""Check traceback logging followed by a raise."""
import logging

try:
    int("invalid")
except ValueError:
    logging.exception("Invalid input")  # [logging-duplicate-traceback]
    raise

try:
    int("invalid")
except ValueError as error:
    logging.error("Failed", exc_info=True)  # [logging-duplicate-traceback]
    raise RuntimeError from error

try:
    int("invalid")
except ValueError:
    logging.exception("Failed")
    raise RuntimeError from None

try:
    int("invalid")
except ValueError:
    logging.exception("Failed", exc_info=False)
    raise

try:
    int("invalid")
except ValueError:
    logging.exception("Handled")
