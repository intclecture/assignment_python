from os import environ
import logging

BASE_CURRENCY = environ.get("BASE_CURRENCY", "USD")
LOG_LEVEL = environ.get("LOG_LEVEL", "WARNING")
logging.basicConfig(level=LOG_LEVEL)
