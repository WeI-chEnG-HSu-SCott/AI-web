# Scheduled relay

This is a manually started foreground program. It turns the relay-powered device on from 08:00 inclusive until 17:00 exclusive, using the Raspberry Pi's local timezone.

Install:

```bash
sudo apt update
sudo apt install -y python3-gpiozero
```

Run with the default settings:

```bash
python3 raspberrypi/scheduled-relay/scheduled_relay.py
```

Defaults:

```text
RELAY_GPIO=23
RELAY_ACTIVE_LOW=1
08:00 <= time < 17:00
```

For a relay module whose input is active-low:

```bash
RELAY_GPIO=23 RELAY_ACTIVE_LOW=1 python3 raspberrypi/scheduled-relay/scheduled_relay.py
```

For an active-high relay module:

```bash
RELAY_GPIO=23 RELAY_ACTIVE_LOW=0 python3 raspberrypi/scheduled-relay/scheduled_relay.py
```

Test the schedule without energizing the relay:

```bash
DRY_RUN=1 python3 raspberrypi/scheduled-relay/scheduled_relay.py
```

Stop with `Ctrl+C`. The program forces the relay output off before exiting.
