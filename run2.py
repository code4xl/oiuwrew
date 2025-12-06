import requests
import time
import json

# === Config ===
sheet_id = "68ebd0be3d0b66c27bbe55a5"
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY4OGNlMWVjNmM0NDgyY2VjYzIxZDc4OCIsImVtYWlsIjoidGVzdEBmeXJlZ2lnLmNvbSIsInR5cGUiOiJBZG1pbiIsImlhdCI6MTc2MDY1MzgxMiwiZXhwIjoxNzYyNzI3NDEyfQ.JDcl0aEDmJnOOCR6JZAVzLNwUYTuMUI5GTMjj8mubiQ"

url = f"https://backend.safpack.org/api/v1/playbook/enter-value/{sheet_id}"

bodies = [
    {
        "attributes": ["7 Aug 2025", 34890, 0.00, 0.00, 971, 1610, 0.00, 0.00, 32309],
        "date": "2025-08-07",
        "subrows": {}
    },
    {
        "attributes": ["8 Aug 2025", 32309, 0.00, 0.00, 1948, 0.00, 0.00, 0.00, 30361],
        "date": "2025-08-08",
        "subrows": {}
    },
    {
        "attributes": ["9 Aug 2025", 30361, 0.00, 0.00, 0.00, 1610, 0.00, 0.00, 28751],
        "date": "2025-08-09",
        "subrows": {}
    },
    {
        "attributes": ["10 Aug 2025", 28751, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 28751],
        "date": "2025-08-10",
        "subrows": {}
    },
    {
        "attributes": ["11 Aug 2025", 28751, 386, 0.00, 1941, 0.00, 0.00, 0.00, 27197],
        "date": "2025-08-11",
        "subrows": {}
    },
    {
        "attributes": ["12 Aug 2025", 27197, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 27197],
        "date": "2025-08-12",
        "subrows": {}
    },
    {
        "attributes": ["13 Aug 2025", 27197, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 27197],
        "date": "2025-08-13",
        "subrows": {}
    },
    {
        "attributes": ["14 Aug 2025", 27197, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 27197],
        "date": "2025-08-14",
        "subrows": {}
    },
    {
        "attributes": ["15 Aug 2025", 27197, 0.00, 350, 0.00, 483, 0.00, 0.00, 26364],
        "date": "2025-08-15",
        "subrows": {}
    },
    {
        "attributes": ["16 Aug 2025", 26364, 0.00, 0.00, 0.00, 1127, 0.00, 0.00, 25237],
        "date": "2025-08-16",
        "subrows": {}
    },
    {
        "attributes": ["17 Aug 2025", 25237, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25237],
        "date": "2025-08-17",
        "subrows": {}
    },
    {
        "attributes": ["18 Aug 2025", 25237, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25237],
        "date": "2025-08-18",
        "subrows": {}
    },
    {
        "attributes": ["19 Aug 2025", 25237, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25237],
        "date": "2025-08-19",
        "subrows": {}
    },
    {
        "attributes": ["20 Aug 2025", 25237, 700, 0.00, 1620, 0.00, 0.00, 0.00, 24317],
        "date": "2025-08-20",
        "subrows": {}
    },
    {
        "attributes": ["21 Aug 2025", 24317, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 24317],
        "date": "2025-08-21",
        "subrows": {}
    },
    {
        "attributes": ["22 Aug 2025", 24317, 2881, 350, 1100, 0.00, 0.00, 0.00, 25748],
        "date": "2025-08-22",
        "subrows": {}
    },
    {
        "attributes": ["23 Aug 2025", 25748, 0.00, 0.00, 1620, 0.00, 0.00, 0.00, 24128],
        "date": "2025-08-23",
        "subrows": {}
    },
    {
        "attributes": ["24 Aug 2025", 24128, 336, 0.00, 0.00, 0.00, 0.00, 0.00, 24465],
        "date": "2025-08-24",
        "subrows": {}
    },
    {
        "attributes": ["25 Aug 2025", 24465, 1519, 0.00, 2775, 0.00, 0.00, 0.00, 23209],
        "date": "2025-08-25",
        "subrows": {}
    },
    {
        "attributes": ["26 Aug 2025", 23209, 0.00, 0.00, 0.00, 143, 0.00, 0.00, 23066],
        "date": "2025-08-26",
        "subrows": {}
    },
    {
        "attributes": ["27 Aug 2025", 23066, 0.00, 0.00, 1121, 64, 0.00, 0.00, 21880],
        "date": "2025-08-27",
        "subrows": {}
    },
    {
        "attributes": ["28 Aug 2025", 21880, 2100, 0.00, 0.00, 0.00, 0.00, 0.00, 23980],
        "date": "2025-08-28",
        "subrows": {}
    },
    {
        "attributes": ["29 Aug 2025", 23980, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 23980],
        "date": "2025-08-29",
        "subrows": {}
    },
    {
        "attributes": ["30 Aug 2025", 23980, 1838, 0.00, 439, 0.00, 0.00, 0.00, 25380],
        "date": "2025-08-30",
        "subrows": {}
    },
    {
        "attributes": ["31 Aug 2025", 25380, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 25380],
        "date": "2025-08-31",
        "subrows": {}
    }
]

headers = {
    "Content-Type": "application/json"
}
cookies = {
    "token": token
}
# === Execution ===
start_time = time.time()

for i, body in enumerate(bodies, start=1):
    try:
        response = requests.post(url, headers=headers, cookies=cookies, json=body)
        print(f"[{i}] Status: {response.status_code} | Date: {body['date']}")
        if response.status_code != 200:
            print("Response:", response.text)
    except Exception as e:
        print(f"Error on {body['date']}: {e}")

end_time = time.time()

print(f"\nTotal time taken: {end_time - start_time:.2f} seconds")
