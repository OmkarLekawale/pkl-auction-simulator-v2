import logging

from auction_sim.logging_config import setup_config


logger = logging.getLogger(__name__)


def main() -> None:
    setup_config()
    logger.info("Starting auction simulator")
    print("Hello from auction-sim!")
