import asyncio
from bleak import BleakScanner
from datetime import datetime

SCALE_NAME = "MIBFS"
SERVICE_UUID = "0000181b-0000-1000-8000-00805f9b34fb"

def parse_mibfs(data: bytes):
    if len(data) < 13:
        return None

    return {
        "flags1": data[0],
        "flags2": data[1],
        "datetime": datetime(
            int.from_bytes(data[2:4], "little"),
            data[4],
            data[5],
            data[6],
            data[7],
            data[8],
        ),
        "impedance": int.from_bytes(data[9:11], "little", signed=True),
        "weight_kg": int.from_bytes(data[11:13], "little") / 200,
        "raw": data.hex(" "),
    }

def callback(device, advertisement_data):
    if device.name != SCALE_NAME:
        return

    data = advertisement_data.service_data.get(SERVICE_UUID)
    if not data:
        return

    parsed = parse_mibfs(data)
    if parsed:
        print(parsed)

async def main():
    scanner = BleakScanner(callback)
    await scanner.start()
    print("Skanuję wagę MIBFS...")
    await asyncio.sleep(60)
    await scanner.stop()

asyncio.run(main())