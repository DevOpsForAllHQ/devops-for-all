import logging

logging.basicConfig(
    filename="tools.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logging.debug("Reading the config")
logging.info("Check started")
logging.warning("Disk is at 85%")
logging.error("orders API is down")
