import json
# 68a207f84d2be89257b0405b
def transform_data(input_array):
    output_array = []
    
    for index, item in enumerate(input_array):
        transformed_item = {
            "rowIndex": index + 1,
            "attributes": item["attributes"],
            "targetDate": item["createdAt"],
            "subrows": {}
        }
        output_array.append(transformed_item)
    
    return output_array

def save_to_file(data, filename="output.json"):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
    
    # Read the file
    with open(filename, 'r') as f:
        content = f.read()
    
    # Rewrite with custom formatting
    with open(filename, 'w') as f:
        lines = content.split('\n')
        output_lines = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if '"attributes": [' in line:
                # Collect all attribute lines until closing bracket
                attr_lines = [line.split('[')[1].strip()]
                i += 1
                while ']' not in lines[i]:
                    attr_lines.append(lines[i].strip())
                    i += 1
                attr_lines.append(lines[i].strip())
                # Combine into one line
                combined = '"attributes": [' + ''.join(attr_lines).replace('\n', '')
                output_lines.append(' ' * 8 + combined)
            else:
                output_lines.append(line)
            i += 1
        f.write('\n'.join(output_lines))
    
    print(f"Data saved to {filename}")




# Input your array here
input_data = [
    {
        "_id": "68efe53f3d0b66c27bbe6b5d",
        "attributes": [
            "1 Aug 2025",
            428,
            0,
            180,
            0,
            248
        ],
        "closingsubrows": [],
        "createdAt": "2025-08-01T00:00:00.000Z",
        "updatedAt": "2025-08-01T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f0fe7b3d0b66c27bbeda4c",
        "attributes": [
            "2 Aug 2025",
            248,
            0,
            210,
            "",
            38
        ],
        "createdAt": "2025-08-02T00:00:00.000Z",
        "updatedAt": "2025-10-16T15:25:41.337Z",
        "__v": 0
    },
    {
        "_id": "68f12f3a3d0b66c27bc0fc04",
        "attributes": [
            "3 Aug 2025",
            38,
            0,
            0,
            0,
            38
        ],
        "createdAt": "2025-08-03T00:00:00.000Z",
        "updatedAt": "2025-08-03T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f12f423d0b66c27bc0fd15",
        "attributes": [
            "4 Aug 2025",
            38,
            0,
            0,
            0,
            38
        ],
        "createdAt": "2025-08-04T00:00:00.000Z",
        "updatedAt": "2025-08-04T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f12f573d0b66c27bc0fdf9",
        "attributes": [
            "5 Aug 2025",
            38,
            569,
            0,
            0,
            607
        ],
        "createdAt": "2025-08-05T00:00:00.000Z",
        "updatedAt": "2025-08-05T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f12f683d0b66c27bc0fedd",
        "attributes": [
            "6 Aug 2025",
            607,
            0,
            0,
            0,
            607
        ],
        "createdAt": "2025-08-06T00:00:00.000Z",
        "updatedAt": "2025-08-06T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a478bda9671b3b12a64",
        "attributes": [
            "7 Aug 2025",
            607,
            0,
            0,
            0,
            607
        ],
        "createdAt": "2025-08-07T00:00:00.000Z",
        "updatedAt": "2025-08-07T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a4c8bda9671b3b12c5a",
        "attributes": [
            "8 Aug 2025",
            607,
            771,
            0,
            0,
            1378
        ],
        "createdAt": "2025-08-08T00:00:00.000Z",
        "updatedAt": "2025-08-08T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a518bda9671b3b12e1f",
        "attributes": [
            "9 Aug 2025",
            1378,
            0,
            0,
            0,
            1378
        ],
        "createdAt": "2025-08-09T00:00:00.000Z",
        "updatedAt": "2025-08-09T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a568bda9671b3b1301b",
        "attributes": [
            "10 Aug 2025",
            1378,
            0,
            0,
            0,
            1378
        ],
        "createdAt": "2025-08-10T00:00:00.000Z",
        "updatedAt": "2025-08-10T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a5b8bda9671b3b13211",
        "attributes": [
            "11 Aug 2025",
            1378,
            0,
            0,
            0,
            1378
        ],
        "createdAt": "2025-08-11T00:00:00.000Z",
        "updatedAt": "2025-08-11T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a608bda9671b3b13409",
        "attributes": [
            "12 Aug 2025",
            1378,
            0,
            0,
            0,
            1378
        ],
        "createdAt": "2025-08-12T00:00:00.000Z",
        "updatedAt": "2025-08-12T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a658bda9671b3b13604",
        "attributes": [
            "13 Aug 2025",
            1378,
            0,
            0,
            0,
            1378
        ],
        "createdAt": "2025-08-13T00:00:00.000Z",
        "updatedAt": "2025-08-13T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a6b8bda9671b3b13863",
        "attributes": [
            "14 Aug 2025",
            1378,
            927,
            0,
            0,
            2305
        ],
        "createdAt": "2025-08-14T00:00:00.000Z",
        "updatedAt": "2025-08-14T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a708bda9671b3b13a54",
        "attributes": [
            "15 Aug 2025",
            2305,
            0,
            0,
            0,
            2305
        ],
        "createdAt": "2025-08-15T00:00:00.000Z",
        "updatedAt": "2025-08-15T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a748bda9671b3b13be4",
        "attributes": [
            "16 Aug 2025",
            2305,
            0,
            0,
            0,
            2305
        ],
        "createdAt": "2025-08-16T00:00:00.000Z",
        "updatedAt": "2025-08-16T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a798bda9671b3b13de7",
        "attributes": [
            "17 Aug 2025",
            2305,
            0,
            0,
            0,
            2305
        ],
        "createdAt": "2025-08-17T00:00:00.000Z",
        "updatedAt": "2025-08-17T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a7e8bda9671b3b13fdd",
        "attributes": [
            "18 Aug 2025",
            2305,
            0,
            0,
            0,
            2305
        ],
        "createdAt": "2025-08-18T00:00:00.000Z",
        "updatedAt": "2025-08-18T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a828bda9671b3b141bf",
        "attributes": [
            "19 Aug 2025",
            2305,
            1389,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-19T00:00:00.000Z",
        "updatedAt": "2025-08-19T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a878bda9671b3b143a7",
        "attributes": [
            "20 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-20T00:00:00.000Z",
        "updatedAt": "2025-08-20T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a8c8bda9671b3b1453f",
        "attributes": [
            "21 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-21T00:00:00.000Z",
        "updatedAt": "2025-08-21T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a928bda9671b3b14762",
        "attributes": [
            "22 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-22T00:00:00.000Z",
        "updatedAt": "2025-08-22T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a978bda9671b3b14990",
        "attributes": [
            "23 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-23T00:00:00.000Z",
        "updatedAt": "2025-08-23T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26a9c8bda9671b3b14b8e",
        "attributes": [
            "24 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-24T00:00:00.000Z",
        "updatedAt": "2025-08-24T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26aa18bda9671b3b14cfd",
        "attributes": [
            "25 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-25T00:00:00.000Z",
        "updatedAt": "2025-08-25T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26aa48bda9671b3b14dd1",
        "attributes": [
            "26 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-26T00:00:00.000Z",
        "updatedAt": "2025-08-26T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26aa78bda9671b3b14ea1",
        "attributes": [
            "27 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-27T00:00:00.000Z",
        "updatedAt": "2025-08-27T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26aaa8bda9671b3b14f71",
        "attributes": [
            "28 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-28T00:00:00.000Z",
        "updatedAt": "2025-08-28T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26aad8bda9671b3b15041",
        "attributes": [
            "29 Aug 2025",
            3694,
            0,
            0,
            0,
            3694
        ],
        "createdAt": "2025-08-29T00:00:00.000Z",
        "updatedAt": "2025-08-29T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26ab08bda9671b3b15111",
        "attributes": [
            "30 Aug 2025",
            3694,
            764,
            0,
            0,
            4458
        ],
        "createdAt": "2025-08-30T00:00:00.000Z",
        "updatedAt": "2025-08-30T00:00:00.000Z",
        "__v": 0
    },
    {
        "_id": "68f26ab38bda9671b3b151e1",
        "attributes": [
            "31 Aug 2025",
            4458,
            0,
            0,
            0,
            4458
        ],
        "createdAt": "2025-08-31T00:00:00.000Z",
        "updatedAt": "2025-08-31T00:00:00.000Z",
        "__v": 0
    }
]

# Transform and print
output_data = transform_data(input_data)
# print(json.dumps(output_data, indent=4))
save_to_file(output_data, "29.js")


