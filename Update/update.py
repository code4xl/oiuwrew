import requests
import time
import json

# === Config ===
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY4OGNlMWVjNmM0NDgyY2VjYzIxZDc4OCIsImVtYWlsIjoidGVzdEBmeXJlZ2lnLmNvbSIsInR5cGUiOiJBZG1pbiIsImlhdCI6MTc2MDY1MzgxMiwiZXhwIjoxNzYyNzI3NDEyfQ.JDcl0aEDmJnOOCR6JZAVzLNwUYTuMUI5GTMjj8mubiQ"

headers = {
    "Content-Type": "application/json"
}
cookies = {
    "token": token
}

# Read data from file
with open('data.js', 'r') as f:
    content = f.read()
    # Remove JavaScript syntax and parse as JSON
    content = content.replace('sheetId:', '"sheetId":').replace('data:', '"data":').replace('_id:', '"_id":').replace('attributes:', '"attributes":').replace('createdAt:', '"createdAt":').replace('updatedAt:', '"updatedAt":').replace('__v:', '"__v":')
    sheets_data = json.loads(content)

# === Execution ===
total_start_time = time.time()
overall_results = []

for sheet_index, sheet in enumerate(sheets_data, start=1):
    sheet_id = sheet["sheetId"]
    data_records = sheet["data"]
    
    print(f"\n{'='*60}")
    print(f"Processing Sheet {sheet_index}/{len(sheets_data)}: {sheet_id}")
    print(f"{'='*60}")
    
    sheet_start_time = time.time()
    url = f"https://backend.safpack.org/api/v1/playbook/update-value/{sheet_id}"
    
    success_count = 0
    error_count = 0
    
    for i, record in enumerate(data_records, start=1):
        body = {
            "rowIndex": i,
            "attributes": record["attributes"],
            "targetDate": record["createdAt"],
            "subrows": {}
        }
        
        try:
            response = requests.post(url, headers=headers, cookies=cookies, json=body)
            
            if response.status_code == 200:
                success_count += 1
                print(f"  [{i}/{len(data_records)}] ✓ Success | Date: {body['targetDate']}")
            else:
                error_count += 1
                print(f"  [{i}/{len(data_records)}] ✗ Failed | Status: {response.status_code} | Date: {body['targetDate']}")
                print(f"  Response: {response.text}")
                
        except Exception as e:
            error_count += 1
            print(f"  [{i}/{len(data_records)}] ✗ Error | Date: {body['targetDate']}: {e}")
    
    sheet_end_time = time.time()
    sheet_duration = sheet_end_time - sheet_start_time
    
    result = {
        "sheet_id": sheet_id,
        "total_records": len(data_records),
        "success": success_count,
        "errors": error_count,
        "time_taken": sheet_duration
    }
    overall_results.append(result)
    
    print(f"\n--- Sheet {sheet_id} Summary ---")
    print(f"Total Records: {len(data_records)}")
    print(f"Success: {success_count}")
    print(f"Errors: {error_count}")
    print(f"Time Taken: {sheet_duration:.2f} seconds")

total_end_time = time.time()
total_duration = total_end_time - total_start_time

with open('update_summary2.json', 'w') as f:
    summary = {
        "total_time_taken": total_duration,
        "total_sheets": len(sheets_data),
        "sheets": overall_results
    }
    json.dump(summary, f, indent=4)

print(f"\n{'='*60}")
print(f"OVERALL SUMMARY")
print(f"{'='*60}")
for result in overall_results:
    print(f"\nSheet ID: {result['sheet_id']}")
    print(f"  Records: {result['total_records']} | Success: {result['success']} | Errors: {result['errors']} | Time: {result['time_taken']:.2f}s")

print(f"\n{'='*60}")
print(f"Total Time Taken: {total_duration:.2f} seconds")
print(f"{'='*60}")