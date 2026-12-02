#!/usr/bin/env python3
"""Keep a relay-powered device on from 08:00 inclusive to 17:00 exclusive."""

import logging
import os
import time
from datetime import datetime, time as clock_time

from gpiozero import OutputDevice


RELAY_GPIO = int(os.environ.get("RELAY_GPIO", "23"))
RELAY_ACTIVE_LOW = os.environ.get("RELAY_ACTIVE_LOW", "1") == "1"
START_TIME = clock_time(8, 0)
END_TIME = clock_time(17, 0)
CHECK_SECONDS = float(os.environ.get("CHECK_SECONDS", "1"))
DRY_RUN = os.environ.get("DRY_RUN", "0") == "1"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("scheduled-relay")


def should_be_on(now):
    return START_TIME <= now.time() < END_TIME


def create_relay():
    if DRY_RUN:
        return None
    return OutputDevice(
        RELAY_GPIO,
        active_high=not RELAY_ACTIVE_LOW,
        initial_value=False,
    )


def set_relay(relay, power_on):
    if DRY_RUN:
        logger.info("DRY_RUN relay=%s", "ON" if power_on else "OFF")
        return

    if power_on:
        relay.on()
    else:
        relay.off()

    logger.info("relay=%s", "ON" if power_on else "OFF")


def main():
    relay = create_relay()
    last_state = None

    logger.info(
        "schedule=%s-%s gpio=%s active_low=%s dry_run=%s",
        START_TIME.strftime("%H:%M"),
        END_TIME.strftime("%H:%M"),
        RELAY_GPIO,
        RELAY_ACTIVE_LOW,
        DRY_RUN,
    )

    try:
        while True:
            desired_state = should_be_on(datetime.now())

            if desired_state != last_state:
                set_relay(relay, desired_state)
                last_state = desired_state

            time.sleep(CHECK_SECONDS)
    except KeyboardInterrupt:
        logger.info("stopping")
    finally:
        if relay is not None:
            relay.off()
            relay.close()
        logger.info("relay forced OFF before exit")


if __name__ == "__main__":
    main()
