import random
import json

iterasi = int(input("Jumlah search (Default 30) : "))
if iterasi == 0:
    iterasi = 30
query = [",".join([chr(random.randint(97, 122)) for _ in range(10)]).replace(",","") for word in range(iterasi)]
print(query)
with open("query.json", "w") as f:
    json.dump(query, f)