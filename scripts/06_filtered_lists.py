import requests
import json

url = "https://dummyjson.com/products"

params = {
    "limit": 20,
    "skip": 0
}

response=requests.get(url,params=params, timeout=15)

data= response.json()

print (type(data))
print(data.keys())
#dict_keys(['products', 'total', 'skip', 'limit'])
print(type(data["products"])) #<class 'list'>
#print(data["products"][0])

print(json.dumps(data["products"][0], indent=4))
#dict_keys(['products', 'total', 'skip', 'limit'])

results=[]
for product in data['products']:
    if product['stock']<30:
        results.append(product)
print(results)
print(len(results))

for result in results:
   print(result['title'],result['price'],result['stock']) 