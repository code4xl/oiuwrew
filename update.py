import requests
import time
import json

bodies = [
    {
        "rowIndex": 7,
        "attributes": ["7 Aug 2025", 264.93, 10421.00, 167.00, 10254.00, 10093.94, 424.99],
        "targetDate": "2025-08-07T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 8,
        "attributes": ["8 Aug 2025", 424.99, 10250.00, 232.00, 10018.00, 9862.21, 580.78],
        "targetDate": "2025-08-08T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 9,
        "attributes": ["9 Aug 2025", 580.78, 10735.00, 277.00, 10458.00, 10433.99, 604.79],
        "targetDate": "2025-08-09T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 10,
        "attributes": ["10 Aug 2025", 604.79, 10010.00, 179.00, 9831.00, 9680.09, 755.70],
        "targetDate": "2025-08-10T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 11,
        "attributes": ["11 Aug 2025", 755.70, 595.00, 34.00, 561.00, 581.12, 735.58],
        "targetDate": "2025-08-11T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 12,
        "attributes": ["12 Aug 2025", 735.58, 9495.00, 136.00, 9359.00, 9221.70, 872.88],
        "targetDate": "2025-08-12T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 13,
        "attributes": ["13 Aug 2025", 872.88, 9965.00, 221.00, 9744.00, 9830.04, 786.84],
        "targetDate": "2025-08-13T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 14,
        "attributes": ["14 Aug 2025", 786.84, 9250.00, 190.00, 9060.00, 9037.20, 809.64],
        "targetDate": "2025-08-14T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 15,
        "attributes": ["15 Aug 2025", 809.64, 9652.00, 168.50, 9483.50, 9614.84, 678.30],
        "targetDate": "2025-08-15T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 16,
        "attributes": ["16 Aug 2025", 678.30, 10974.00, 184.00, 10790.00, 10813.73, 654.57],
        "targetDate": "2025-08-16T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 17,
        "attributes": ["17 Aug 2025", 654.57, 9449.00, 146.00, 9303.00, 9207.83, 749.74],
        "targetDate": "2025-08-17T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 18,
        "attributes": ["18 Aug 2025", 749.74, 8630.00, 353.00, 8277.00, 8036.30, 990.44],
        "targetDate": "2025-08-18T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 19,
        "attributes": ["19 Aug 2025", 990.44, 11170.00, 132.00, 11038.00, 10832.56, 1195.88],
        "targetDate": "2025-08-19T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 20,
        "attributes": ["20 Aug 2025", 1195.88, 9525.00, 315.00, 9210.00, 9364.34, 1041.54],
        "targetDate": "2025-08-20T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 21,
        "attributes": ["21 Aug 2025", 1041.54, 10250.00, 179.00, 10071.00, 10128.44, 984.10],
        "targetDate": "2025-08-21T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 22,
        "attributes": ["22 Aug 2025", 984.10, 10325.00, 279.00, 10046.00, 9898.12, 1131.98],
        "targetDate": "2025-08-22T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 23,
        "attributes": ["23 Aug 2025", 1131.98, 8700.00, 255.00, 8445.00, 8523.30, 1053.68],
        "targetDate": "2025-08-23T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 24,
        "attributes": ["24 Aug 2025", 1053.68, 11225.00, 102.00, 11123.00, 10920.00, 1256.68],
        "targetDate": "2025-08-24T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 25,
        "attributes": ["25 Aug 2025", 1256.68, 9200.00, 339.00, 8861.00, 8819.40, 1298.28],
        "targetDate": "2025-08-25T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 26,
        "attributes": ["26 Aug 2025", 1298.28, 5275.00, 152.00, 5123.00, 4991.80, 1429.48],
        "targetDate": "2025-08-26T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 27,
        "attributes": ["27 Aug 2025", 1429.48, 5050.00, 180.00, 4870.00, 4962.90, 1336.58],
        "targetDate": "2025-08-27T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 28,
        "attributes": ["28 Aug 2025", 1336.58, 7225.00, 381.00, 6844.00, 6464.72, 1715.86],
        "targetDate": "2025-08-28T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 29,
        "attributes": ["29 Aug 2025", 1715.86, 7158.00, 117.00, 7041.00, 6976.00, 1780.86],
        "targetDate": "2025-08-29T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 30,
        "attributes": ["30 Aug 2025", 1780.86, 5967.00, 157.00, 5810.00, 5742.00, 1848.86],
        "targetDate": "2025-08-30T00:00:00.000Z",
        "subrows": {}
    },
    {
        "rowIndex": 31,
        "attributes": ["31 Aug 2025", 1848.86, 5200.00, 141.00, 5059.00, 5050.30, 1857.56],
        "targetDate": "2025-08-31T00:00:00.000Z",
        "subrows": {}
    }
]


# === Config ===
sheet_id = "68a207674d2be89257b0404f"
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
