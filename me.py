 
import json

# Open and read the JSON file
with open("class.json") as f:
    """
    parsed=json.load(f)

    """
    cont=f.read()
    parsed = json.loads(cont)  # ✅ Correct function

# Access a value
print(parsed['name'])
print(parsed["hobbies"][2])
print(parsed["college"]['b.tech'][4]["grad"])
