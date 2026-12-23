import logging
from logging import DEBUG, handlers
from pathlib import Path

log_path = Path('log')
log_path.mkdir(exist_ok=True, parents=True)

log_file = log_path / 'day26.log'

logging.basicConfig(
    level=DEBUG,
    format="%(asctime)s %(levelname)s %(name)s %(lineno)s %(funcName)s %(filename)s -%(message)s",
    handlers=[logging.StreamHandler(),logging.FileHandler(log_file,encoding='utf-8')]
)

logger = logging.getLogger(__name__)
logging.debug("这是debug")
logging.info("这是info")
logging.warning("这是warning")
logging.error("这是error")
logging.critical("这是critical")

logger.debug("这是debug")
logger.info("这是info")
logger.warning("这是warning")
logger.error("这是error")
logger.critical("这是critical")
