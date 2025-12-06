import requests
import json

# === Config ===
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY4OGNlMWVjNmM0NDgyY2VjYzIxZDc4OCIsImVtYWlsIjoidGVzdEBmeXJlZ2lnLmNvbSIsInR5cGUiOiJBZG1pbiIsImlhdCI6MTc2MDY1MzgxMiwiZXhwIjoxNzYyNzI3NDEyfQ.JDcl0aEDmJnOOCR6JZAVzLNwUYTuMUI5GTMjj8mubiQ"

headers = {
    "Content-Type": "application/json"
}
cookies = {
    "token": token
}

# Input your array here
input_data = []
with open('sheets.json', 'r') as f:
    input_data = json.load(f)

# === Execution ===
for sheet in input_data:
    sheet_id = sheet["sheetId"]
    sheet_name = sheet["sheetName"]
    attributes = sheet["attributes"]
    
    url = f"https://backend.safpack.org/api/v1/playbook/sheet/{sheet_id}/values?year=2025&month=8"
    
    try:
        response = requests.get(url, headers=headers, cookies=cookies)
        
        if response.status_code == 200:
            data = response.json()
            
            # Write to file
            filename = f"Dumps_Aug/{sheet_name}.js"
            with open(filename, 'w') as f:
                f.write(f"// sheetName: {sheet_name}\n")
                f.write(f"// sheetId: {sheet_id}\n")
                f.write(f"// attributes: {', '.join(attributes)}\n\n")
                
                # Extract the data array from response
                data_array = data.get("data", data)
                f.write(json.dumps(data_array, indent=4))
            
            print(f"✓ {sheet_name} - Data saved to {filename}")
        else:
            print(f"✗ {sheet_name} - Status: {response.status_code}")
            print("Response:", response.text)
            
    except Exception as e:
        print(f"✗ {sheet_name} - Error: {e}")