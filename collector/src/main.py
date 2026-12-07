import asyncio
from bleak import BleakScanner

async def main():
    def on_detect(device, adv):
        print(f"{device.address}  RSSI={adv.rssi}  name={adv.local_name}")

    async with BleakScanner(detection_callback=on_detect):
        await asyncio.sleep(10)

asyncio.run(main())