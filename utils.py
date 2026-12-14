import logging
from functools import wraps

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)
logger = logging.getLogger('smart_lost_found')


def log_action(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info('Running %s', func.__name__)
        try:
            return func(*args, **kwargs)
        except Exception as error:
            logger.warning('%s failed: %s', func.__name__, error)
            raise

    return wrapper
