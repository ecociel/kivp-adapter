#!/usr/bin/env python3
"""Test fetching a single XDF file."""
import requests
from pathlib import Path

# Try fetching one schema's XDF
schema_id = "S00000113"
version = "1.0"
url = f"https://fimportal.de/api/v1/schemas/{schema_id}/{version}/xdf"

print(f"Fetching {url}")
response = requests.get(url, headers={"Accept": "application/xml"})
print(f"Status: {response.status_code}")
print(f"Content-Type: {response.headers.get('content-type')}")
print(f"Content length: {len(response.content)} bytes")
print(f"Starts with '<': {response.content.startswith(b'<')}")
print(f"First 100 bytes: {response.content[:100]}")

if response.status_code == 200:
    dest = Path(f"fim-schemas/{schema_id}_{version}/xdf.xml")
    dest.write_bytes(response.content)
    print(f"Wrote to {dest}")
    print(f"File exists: {dest.exists()}")
    print(f"File size: {dest.stat().st_size}")
