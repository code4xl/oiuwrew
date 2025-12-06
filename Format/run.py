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
        "_id": "68effbed3d0b66c27bbe7277",
        "attributes": [
            "1 Aug 2025",
            0,
            8423,
            "",
            0,
            8423,
            0,
            0,
            8423,
            0
        ],
        "closingsubrows": [],
        "createdAt": "2025-08-01T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:26.769Z",
        "__v": 0
    },
    {
        "_id": "68f0d1ea3d0b66c27bbe74af",
        "attributes": [
            "2 Aug 2025",
            0,
            8245,
            "",
            "",
            8245,
            "",
            0,
            8245,
            0
        ],
        "createdAt": "2025-08-02T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:28.806Z",
        "__v": 0
    },
    {
        "_id": "68f0fdbc3d0b66c27bbecff6",
        "attributes": [
            "3 Aug 2025",
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            0,
            0
        ],
        "createdAt": "2025-08-03T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:30.732Z",
        "__v": 0
    },
    {
        "_id": "68f0fe293d0b66c27bbed424",
        "attributes": [
            "4 Aug 2025",
            0,
            2684,
            "",
            "",
            2684,
            "",
            0,
            2684,
            0
        ],
        "createdAt": "2025-08-04T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:32.669Z",
        "__v": 0
    },
    {
        "_id": "68f102eb3d0b66c27bbf106a",
        "attributes": [
            "5 Aug 2025",
            0,
            6142,
            "",
            "",
            6142,
            "",
            0,
            6142,
            0
        ],
        "createdAt": "2025-08-05T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:34.634Z",
        "__v": 0
    },
    {
        "_id": "68f102fc3d0b66c27bbf12f7",
        "attributes": [
            "6 Aug 2025",
            0,
            8262.5,
            "",
            "",
            8262.5,
            "",
            0,
            8262.5,
            0
        ],
        "createdAt": "2025-08-06T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:35.830Z",
        "__v": 0
    },
    {
        "_id": "68f133873d0b66c27bc10e12",
        "attributes": [
            "7 Aug 2025",
            0,
            8275.5,
            0,
            0,
            0,
            0,
            8275.5,
            8275.5,
            0
        ],
        "createdAt": "2025-08-07T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:37.796Z",
        "__v": 0
    },
    {
        "_id": "68f1339a3d0b66c27bc1114e",
        "attributes": [
            "8 Aug 2025",
            8275.5,
            8422,
            0,
            0,
            0,
            0,
            16697.5,
            8422,
            0
        ],
        "createdAt": "2025-08-08T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:39.766Z",
        "__v": 0
    },
    {
        "_id": "68f133aa3d0b66c27bc11460",
        "attributes": [
            "9 Aug 2025",
            16697.5,
            8371,
            0,
            0,
            0,
            0,
            25068.5,
            8371,
            0
        ],
        "createdAt": "2025-08-09T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:41.738Z",
        "__v": 0
    },
    {
        "_id": "68f133bc3d0b66c27bc11765",
        "attributes": [
            "10 Aug 2025",
            25068.5,
            0,
            0,
            0,
            0,
            0,
            25068.5,
            0,
            0
        ],
        "createdAt": "2025-08-10T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:43.719Z",
        "__v": 0
    },
    {
        "_id": "68f133cb3d0b66c27bc11a6a",
        "attributes": [
            "11 Aug 2025",
            25068.5,
            8715,
            0,
            0,
            0,
            0,
            33783.5,
            8715,
            0
        ],
        "createdAt": "2025-08-11T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:45.652Z",
        "__v": 0
    },
    {
        "_id": "68f133da3d0b66c27bc11d7c",
        "attributes": [
            "12 Aug 2025",
            33783.5,
            8645.5,
            0,
            0,
            0,
            0,
            42429,
            8645.5,
            0
        ],
        "createdAt": "2025-08-12T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:46.849Z",
        "__v": 0
    },
    {
        "_id": "68f133f13d0b66c27bc1209c",
        "attributes": [
            "13 Aug 2025",
            42429,
            8760,
            0,
            0,
            0,
            0,
            51189,
            8760,
            0
        ],
        "createdAt": "2025-08-13T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:48.800Z",
        "__v": 0
    },
    {
        "_id": "68f134853d0b66c27bc12469",
        "attributes": [
            "14 Aug 2025",
            51189,
            8603.5,
            0,
            0,
            0,
            0,
            59792.5,
            8603.5,
            0
        ],
        "createdAt": "2025-08-14T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:50.774Z",
        "__v": 0
    },
    {
        "_id": "68f134a23d0b66c27bc1277f",
        "attributes": [
            "15 Aug 2025",
            59792.5,
            11224.5,
            0,
            0,
            0,
            0,
            71017,
            11224.5,
            0
        ],
        "createdAt": "2025-08-15T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:52.735Z",
        "__v": 0
    },
    {
        "_id": "68f134b33d0b66c27bc12a9f",
        "attributes": [
            "16 Aug 2025",
            71017,
            9078.5,
            0,
            0,
            0,
            0,
            80095.5,
            9078.5,
            0
        ],
        "createdAt": "2025-08-16T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:54.706Z",
        "__v": 0
    },
    {
        "_id": "68f134c43d0b66c27bc12dbe",
        "attributes": [
            "17 Aug 2025",
            80095.5,
            0,
            0,
            0,
            0,
            0,
            80095.5,
            0,
            0
        ],
        "createdAt": "2025-08-17T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:56.654Z",
        "__v": 0
    },
    {
        "_id": "68f134d23d0b66c27bc130df",
        "attributes": [
            "18 Aug 2025",
            80095.5,
            4059,
            0,
            0,
            0,
            0,
            84154.5,
            4059,
            0
        ],
        "createdAt": "2025-08-18T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:57.830Z",
        "__v": 0
    },
    {
        "_id": "68f134e03d0b66c27bc133dd",
        "attributes": [
            "19 Aug 2025",
            84154.5,
            8553.5,
            0,
            0,
            0,
            0,
            92708,
            8553.5,
            0
        ],
        "createdAt": "2025-08-19T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:18:59.810Z",
        "__v": 0
    },
    {
        "_id": "68f134f03d0b66c27bc136ed",
        "attributes": [
            "20 Aug 2025",
            92708,
            8111,
            0,
            0,
            0,
            0,
            100819,
            8111,
            0
        ],
        "createdAt": "2025-08-20T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:01.976Z",
        "__v": 0
    },
    {
        "_id": "68f135023d0b66c27bc13a02",
        "attributes": [
            "21 Aug 2025",
            100819,
            8869,
            0,
            0,
            0,
            0,
            109688,
            8869,
            0
        ],
        "createdAt": "2025-08-21T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:03.732Z",
        "__v": 0
    },
    {
        "_id": "68f135113d0b66c27bc13d0b",
        "attributes": [
            "22 Aug 2025",
            109688,
            8139.5,
            0,
            0,
            0,
            0,
            117827.5,
            8139.5,
            0
        ],
        "createdAt": "2025-08-22T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:05.679Z",
        "__v": 0
    },
    {
        "_id": "68f1351f3d0b66c27bc1400e",
        "attributes": [
            "23 Aug 2025",
            117827.5,
            8279.5,
            0,
            0,
            0,
            0,
            126107,
            8279.5,
            0
        ],
        "createdAt": "2025-08-23T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:06.845Z",
        "__v": 0
    },
    {
        "_id": "68f135313d0b66c27bc14319",
        "attributes": [
            "24 Aug 2025",
            126107,
            2874,
            0,
            0,
            0,
            0,
            128981,
            2874,
            0
        ],
        "createdAt": "2025-08-24T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:08.816Z",
        "__v": 0
    },
    {
        "_id": "68f135403d0b66c27bc14623",
        "attributes": [
            "25 Aug 2025",
            128981,
            10664.5,
            0,
            0,
            0,
            0,
            139645.5,
            10664.5,
            0
        ],
        "createdAt": "2025-08-25T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:10.795Z",
        "__v": 0
    },
    {
        "_id": "68f135593d0b66c27bc14940",
        "attributes": [
            "26 Aug 2025",
            139645.5,
            9881.5,
            0,
            0,
            0,
            0,
            149527,
            9881.5,
            0
        ],
        "createdAt": "2025-08-26T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:12.747Z",
        "__v": 0
    },
    {
        "_id": "68f1356e3d0b66c27bc14c5d",
        "attributes": [
            "27 Aug 2025",
            149527,
            8536,
            0,
            0,
            0,
            0,
            158063,
            8536,
            0
        ],
        "createdAt": "2025-08-27T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:14.698Z",
        "__v": 0
    },
    {
        "_id": "68f135803d0b66c27bc14f70",
        "attributes": [
            "28 Aug 2025",
            158063,
            10112.5,
            0,
            0,
            0,
            0,
            168175.5,
            10112.5,
            0
        ],
        "createdAt": "2025-08-28T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:15.869Z",
        "__v": 0
    },
    {
        "_id": "68f135903d0b66c27bc15280",
        "attributes": [
            "29 Aug 2025",
            168175.5,
            9275,
            0,
            0,
            0,
            0,
            177450.5,
            9275,
            0
        ],
        "createdAt": "2025-08-29T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:17.812Z",
        "__v": 0
    },
    {
        "_id": "68f135a23d0b66c27bc1558b",
        "attributes": [
            "30 Aug 2025",
            177450.5,
            9335,
            0,
            0,
            0,
            0,
            186785.5,
            9335,
            0
        ],
        "createdAt": "2025-08-30T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:19.777Z",
        "__v": 0
    },
    {
        "_id": "68f135b03d0b66c27bc158a3",
        "attributes": [
            "31 Aug 2025",
            186785.5,
            4778.5,
            0,
            0,
            0,
            0,
            191564,
            4778.5,
            0
        ],
        "createdAt": "2025-08-31T00:00:00.000Z",
        "updatedAt": "2025-10-18T14:19:21.738Z",
        "__v": 0
    }
]

# Transform and print
output_data = transform_data(input_data)
# print(json.dumps(output_data, indent=4))
save_to_file(output_data, "fibc_tie.js")


