import logging
from functools import wraps

logger = logging.getLogger("CampusHubERP")


def handle_errors(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        try:
            return function(*args, **kwargs)

        except ValueError as error:
            logger.error("Value Error: %s", error)
            print("Invalid value:", error)

        except Exception as error:
            logger.exception("Unexpected error occurred")
            print("Something went wrong:", error)

    return wrapper