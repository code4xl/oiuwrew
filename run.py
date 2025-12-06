import requests
import time
import json

# === Config ===
sheet_id = "68ebd0be3d0b66c27bbe55a5"
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY4OGNlMWVjNmM0NDgyY2VjYzIxZDc4OCIsImVtYWlsIjoidGVzdEBmeXJlZ2lnLmNvbSIsInR5cGUiOiJBZG1pbiIsImlhdCI6MTc2MDY1MzgxMiwiZXhwIjoxNzYyNzI3NDEyfQ.JDcl0aEDmJnOOCR6JZAVzLNwUYTuMUI5GTMjj8mubiQ"

url = f"https://backend.safpack.org/api/v1/playbook/enter-value/{sheet_id}"

bodies = [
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
