from bleak import BleakScanner
import json
from datetime import datetime
from bleak.backends.device import BLEDevice
from bleak.backends.scanner import AdvertisementData
from custom_types import Observation
from db import executemany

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

def device_data_to_json(device_data: BLEDevice) -> str:
    return json.dumps({
            "address": device_data.address,
            "name": device_data.name,
            "details": device_data.details,
        }, default=str)
    
def advertisment_data_to_json(advertisement_data: AdvertisementData) -> str:
    return json.dumps({
            "local_name": advertisement_data.local_name,
            "manufacturer_data": {
                company_id: data.hex()
                for company_id, data in advertisement_data.manufacturer_data.items()
            },
            "service_data": {
                service_uuid: data.hex()
                for service_uuid, data in advertisement_data.service_data.items()
            },
            "service_uuids": advertisement_data.service_uuids,
            "tx_power": advertisement_data.tx_power,
            "rssi": advertisement_data.rssi,
            "platform_data": advertisement_data.platform_data,
        }, default=str)

def add_observations_to_db(observations: list[Observation]) -> int:
    if not observations:
        return 0

    sql = """
        INSERT INTO observations (
            time_of_observation,
            address,
            rssi,
            device_data,
            advertisement_data
        )
        VALUES (%s, %s, %s, %s, %s)
    """

    rows = []
    for observation in observations:
        json_device_data = device_data_to_json(observation["device_data"])
        json_advertisement_data = advertisment_data_to_json(observation["advertisement_data"])

        rows.append((
            datetime.now(),
            observation["address"],
            observation["rssi"],
            json_device_data,
            json_advertisement_data,
        ))

    return executemany(sql, rows)