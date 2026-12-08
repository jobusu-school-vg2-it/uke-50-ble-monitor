from typing import TypedDict
from bleak.backends.device import BLEDevice
from bleak.backends.scanner import AdvertisementData

class Observation(TypedDict):
    address: str
    rssi: int
    device_data: BLEDevice
    advertisement_data: AdvertisementData