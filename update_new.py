import requests
import time
import json

bodies = [
    {
        "rowIndex": 7,
        "attributes": ["7 Aug 2025", 45638.75, 10093.94, 0.00, 12888.23, 2291.46, 0.00, 40553.00],
        "targetDate": "2025-08-07T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 8,
        "attributes": ["8 Aug 2025", 40553.00, 9862.21, 0.00, 7751.27, 1023.44, 0.00, 41640.50],
        "targetDate": "2025-08-08T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 9,
        "attributes": ["9 Aug 2025", 41640.50, 10433.99, 0.00, 11174.80, 2538.71, 0.00, 38360.98],
        "targetDate": "2025-08-09T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 10,
        "attributes": ["10 Aug 2025", 38360.98, 9680.09, 0.00, 1305.51, 0.00, 0.00, 46735.56],
        "targetDate": "2025-08-10T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 11,
        "attributes": ["11 Aug 2025", 46735.56, 581.12, 0.00, 10353.85, 794.86, 0.00, 36167.97],
        "targetDate": "2025-08-11T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 12,
        "attributes": ["12 Aug 2025", 36167.97, 9221.70, 0.00, 10352.26, 0.00, 0.00, 35037.41],
        "targetDate": "2025-08-12T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 13,
        "attributes": ["13 Aug 2025", 35037.41, 9830.04, 0.00, 7941.34, 2756.48, 0.00, 34169.63],
        "targetDate": "2025-08-13T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 14,
        "attributes": ["14 Aug 2025", 34169.63, 9037.20, 0.00, 10850.19, 1781.55, 0.00, 30575.09],
        "targetDate": "2025-08-14T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 15,
        "attributes": ["15 Aug 2025", 30575.09, 9614.84, 0.00, 11025.29, 0.00, 0.00, 29164.64],
        "targetDate": "2025-08-15T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 16,
        "attributes": ["16 Aug 2025", 29164.64, 10813.73, 0.00, 8916.05, 2656.19, 0.00, 28406.13],
        "targetDate": "2025-08-16T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 17,
        "attributes": ["17 Aug 2025", 28406.13, 9207.83, 0.00, 0.00, 0.00, 0.00, 37613.96],
        "targetDate": "2025-08-17T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 18,
        "attributes": ["18 Aug 2025", 37613.96, 8036.30, 0.00, 9975.21, 4825.82, 0.00, 30849.23],
        "targetDate": "2025-08-18T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 19,
        "attributes": ["19 Aug 2025", 30849.23, 10832.56, 0.00, 7604.83, 1794.03, 0.00, 32282.93],
        "targetDate": "2025-08-19T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 20,
        "attributes": ["20 Aug 2025", 32282.93, 9364.34, 0.00, 9298.51, 2128.76, 0.00, 30220.00],
        "targetDate": "2025-08-20T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 21,
        "attributes": ["21 Aug 2025", 30220.00, 10128.44, 0.00, 9420.40, 0.00, 0.00, 30928.04],
        "targetDate": "2025-08-21T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 22,
        "attributes": ["22 Aug 2025", 30928.04, 9898.12, 0.00, 9346.20, 0.00, 0.00, 31479.96],
        "targetDate": "2025-08-22T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 23,
        "attributes": ["23 Aug 2025", 31479.96, 8523.30, 0.00, 10014.50, 0.00, 0.00, 29988.76],
        "targetDate": "2025-08-23T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 24,
        "attributes": ["24 Aug 2025", 29988.76, 10920.00, 0.00, 2513.60, 0.00, 0.00, 38395.16],
        "targetDate": "2025-08-24T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 25,
        "attributes": ["25 Aug 2025", 38395.16, 8819.40, 0.00, 7982.60, 3018.00, 0.00, 36213.96],
        "targetDate": "2025-08-25T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 26,
        "attributes": ["26 Aug 2025", 36213.96, 4991.80, 0.00, 8727.47, 1236.48, 0.00, 31241.81],
        "targetDate": "2025-08-26T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 27,
        "attributes": ["27 Aug 2025", 31241.81, 4962.90, 0.00, 8372.16, 339.90, 0.00, 27492.65],
        "targetDate": "2025-08-27T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 28,
        "attributes": ["28 Aug 2025", 27492.65, 6464.72, 0.00, 8040.90, 2554.70, 0.00, 23361.77],
        "targetDate": "2025-08-28T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 29,
        "attributes": ["29 Aug 2025", 23361.77, 6976.00, 0.00, 6711.00, 492.00, 0.00, 23134.77],
        "targetDate": "2025-08-29T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 30,
        "attributes": ["30 Aug 2025", 23134.77, 5742.00, 0.00, 5158.40, 889.30, 0.00, 22829.07],
        "targetDate": "2025-08-30T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 31,
        "attributes": ["31 Aug 2025", 22829.07, 5050.30, 0.00, 0.00, 0.00, 0.00, 27879.37],
        "targetDate": "2025-08-31T00:00:00.000Z",
        "subrows": {}
    }
]


# === Config ===
sheet_id = "68a207f84d2be89257b0405b"
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY4OGNlMWVjNmM0NDgyY2VjYzIxZDc4OCIsImVtYWlsIjoidGVzdEBmeXJlZ2lnLmNvbSIsInR5cGUiOiJBZG1pbiIsImlhdCI6MTc2MDY1MzgxMiwiZXhwIjoxNzYyNzI3NDEyfQ.JDcl0aEDmJnOOCR6JZAVzLNwUYTuMUI5GTMjj8mubiQ"

url = f"https://backend.safpack.org/api/v1/playbook/update-value/{sheet_id}"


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
        print(f"[{i}] Status: {response.status_code} | Target Date: {body['targetDate']}")
        if response.status_code != 200:
            print("Response:", response.text)
    except Exception as e:
        print(f"Error on {body['targetDate']}: {e}")

end_time = time.time()

print(f"\nTotal time taken: {end_time - start_time:.2f} seconds")
