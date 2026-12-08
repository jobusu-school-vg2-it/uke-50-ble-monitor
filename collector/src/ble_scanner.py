from bleak import BleakScanner
import asyncio
from custom_types import Observation

async def discover(timeout=10.0) -> list[Observation]:
    raw_observations = await BleakScanner.discover(
        timeout=timeout,
        return_adv=True
    )
    
    observations: list[Observation] = []
    
    for _, (device, advertisement) in raw_observations.items():
        observations.append({
            "address": device.address,
            "rssi": advertisement.rssi,
            "device_data": device,
            "advertisement_data": advertisement
        })
    
    return observations