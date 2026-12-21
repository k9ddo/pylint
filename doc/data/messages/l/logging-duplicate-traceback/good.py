import logging

try:
    int("invalid")
except ValueError:
    logging.error("Invalid input")
    raise
