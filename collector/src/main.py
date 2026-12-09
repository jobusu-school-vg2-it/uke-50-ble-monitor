import asyncio
from ble_scanner import discover, add_observations_to_db

async def main():
    ble_observations = await discover(timeout=15)
    add_observations_to_db(ble_observations)

asyncio.run(main())