import asyncio
import time
from ble_scanner import discover, add_observations_to_db

INTERVAL_MINUTES = 10
INTERVAL_SECONDS = INTERVAL_MINUTES * 60

async def main():
    while True:
        seconds_until_next_interval = (-time.time()) % INTERVAL_SECONDS
        await asyncio.sleep(seconds_until_next_interval)

        ble_observations = await discover(timeout=15)
        add_observations_to_db(ble_observations)

asyncio.run(main())