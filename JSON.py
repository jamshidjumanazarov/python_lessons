import json

data = {
    "Model": "Malibu",
    "Rang": "Qora",
    "Yil": 2020,
    "Narh": 40000
}

json_data = json.dumps(data, indent=4)

print(json_data)

import json
talaba_json = """{"ism":"Hasan","familiya":"Husanov","tyil":2000}"""
talaba = json.loads(talaba_json)
print(talaba["ism"], talaba["familiya"])

import json
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)
with open("talaba.json", "w") as file:
    json.dump(talaba, file, indent=4)

import json

talabalar_json = """
{
    "student": [
        {
            "id": "01",
            "name": "Tom",
            "lastname": "Price",
            "year": 4,
            "faculty": "Engineering"
        },
        {
            "id": "02",
            "name": "Nick",
            "lastname": "Thameson",
            "year": 3,
            "faculty": "Computer Science"
        },
        {
            "id": "03",
            "name": "John",
            "lastname": "Doe",
            "year": 2,
            "faculty": "ICT"
        }
    ]
}
"""

data = json.loads(talabalar_json)

for talaba in data["student"]:
    print(f"{talaba['name']} {talaba['lastname']}, "
          f"{talaba['year']}-kurs, "
          f"{talaba['faculty']} fakulteti talabasi")