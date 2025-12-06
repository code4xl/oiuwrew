import json
def transform_sheet_data(input_array):
    output_array = []
    
    for item in input_array:
        # Extract attribute names
        attribute_names = [attr["name"] for attr in item["attributes"]]
        
        # Check if any attribute is linked
        is_linked = any(
            attr.get("linkedFrom", {}).get("sheetObjectId") is not None 
            for attr in item["attributes"]
        )
        
        # Count linked columns
        linked_count = sum(
            1 for attr in item["attributes"]
            if attr.get("linkedFrom", {}).get("sheetObjectId") is not None
        )
        
        # Count recurrent columns
        recurrent_count = sum(
            1 for attr in item["attributes"]
            if attr.get("recurrentCheck", {}).get("isRecurrent") == True
        )
        
        # Count neither linked nor recurrent columns
        neither_count = sum(
            1 for attr in item["attributes"]
            if attr.get("linkedFrom", {}).get("sheetObjectId") is None
            and attr.get("recurrentCheck", {}).get("isRecurrent") != True
        )
        
        transformed_item = {
            "sheetId": item["_id"],
            "sheetName": item["sheetName"],
            "attributes": attribute_names,
            "isLinked": is_linked,
            "linkedCount": linked_count,
            "recurrentCount": recurrent_count,
            "Independent": neither_count
        }
        
        output_array.append(transformed_item)
    
    return output_array

def save_to_file(data, filename="sheets.json"):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Data saved to {filename}")

# Input your array here
input_data = []
with open('sheetsData.json', 'r') as f:
    input_data = json.load(f)

# Transform and save to file
output_data = transform_sheet_data(input_data)
save_to_file(output_data)