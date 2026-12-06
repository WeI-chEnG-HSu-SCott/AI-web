#!/usr/bin/env python3
"""Maintenance / Manual Override Mode: Keep relay forced ON until exited."""

import logging
import os
import time

from gpiozero import OutputDevice


RELAY_GPIO = int(os.environ.get("RELAY_GPIO", "24"))
RELAY_ACTIVE_LOW = os.environ.get("RELAY_ACTIVE_LOW", "0") == "1"
DRY_RUN = os.environ.get("DRY_RUN", "0") == "1"
CHECK_INTERVAL = float(os.environ.get("CHECK_INTERVAL", "1.0"))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("relay-maintenance")


def create_relay():
    if DRY_RUN:
        return None
    return OutputDevice(
        RELAY_GPIO,
        active_high=not RELAY_ACTIVE_LOW,
        initial_value=False,
    )


def main():
    logger.info("=== MAINTENANCE MODE / MANUAL OVERRIDE ACTIVATED ===")
    logger.info(
        "gpio=%s active_low=%s dry_run=%s",
        RELAY_GPIO,
        RELAY_ACTIVE_LOW,
        DRY_RUN,
    )

    relay = create_relay()

    if DRY_RUN:
        logger.info("DRY_RUN: Relay set to FORCED ON")
    else:
        relay.on()
        logger.info("Relay power ON (GPIO%s)", RELAY_GPIO)

    logger.info("Press Ctrl+C to exit maintenance mode and power off relay.")

    try:
        while True:
            time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        logger.info("Maintenance mode interrupted by user.")
    finally:
        logger.info("Exiting maintenance mode... Shutting down relay.")
        if relay is not None:
            relay.off()
            relay.close()
        logger.info("Relay forced OFF. Safety release complete.")


if __name__ == "__main__":
    main()
