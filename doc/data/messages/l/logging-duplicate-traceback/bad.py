import logging

try:
    int("invalid")
except ValueError:
    logging.exception("Invalid input")  # [logging-duplicate-traceback]
    raise
