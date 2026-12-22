import logging
from datetime import datetime

logging.basicConfig(level=logging.CRITICAL)
logging.debug(datetime.now())
logging.info(datetime.now())
logging.warning(datetime.now())
logging.error(datetime.now())
logging.critical(datetime.now())
