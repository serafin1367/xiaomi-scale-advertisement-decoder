# Xiaomi Scale BLE Reader

Lightweight Python tool for reading data from Xiaomi Mi Body Composition Scale 2 (MIBFS) via Bluetooth Low Energy (BLE).

The tool passively listens to BLE advertisements and extracts:
- weight (kg)
- impedance (Ω)
- timestamp

No pairing or active connection is required.

---

## Features

- Passive BLE scanning (no pairing)
- Real-time measurement decoding
- Detection of final stable measurements
- Filtering of invalid readings
- Simple and extensible codebase

---

## Requirements

- Python 3.10+
- Bluetooth 4.0+ adapter
- OS with BLE support (Linux / Windows / macOS)

Install dependencies:

```bash
pip install bleak