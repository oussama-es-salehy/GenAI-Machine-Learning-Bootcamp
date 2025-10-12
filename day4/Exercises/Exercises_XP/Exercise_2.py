import json

sampleJson = '''
{
    "company": {
        "employee": {
            "name": "emma",
            "payable": {
                "salary": 7000,
                "bonus": 800
            }
        }
    }
}
'''
data = json.loads(sampleJson)
print(data["company"]["employee"]["payable"]["salary"])

data["company"]["employee"]["birth_date"]="2025-10-09"
print(data)
with open("dat.json", "w") as fichier:
    json.dump(data, fichier, indent=4)