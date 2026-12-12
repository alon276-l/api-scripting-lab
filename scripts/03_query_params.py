import requests

url= "https://dummyjson.com/products/"

params= {
    "limit": 5,
    "skip": 10
    }

response = requests.get(url, params=params, timeout=10)

print(response.status_code)
print(response.json())


response= requests.get(url, params=params, timeout=10)


url= "https://dummyjson.com/products/"

params= {
    "limit": 3,
    "skip": 20
    }   

response = requests.get(url, params=params, timeout=10)
print(response.url)
print(response.status_code)
if response.status_code == 200:
    data = response.json()
    print(data["products"][0]["title"])
    print(data["products"][0]["price"])
    print(data["products"][0]["stock"])

'''
Another option
if response.status_code == 200:
    data = response.json()
    product = data["products"][0]

    print(product["title"])
    print(product["price"])
    print(product["stock"])
'''