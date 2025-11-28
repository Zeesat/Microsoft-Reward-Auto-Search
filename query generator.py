import random
import json

query = [",".join([chr(random.randint(97, 122)) for _ in range(10)]).replace(",","") for word in range(30)]
print(query)
with open("query.json", "w") as f:
    json.dump(query, f)