import requests

url = "https://dummyjson.com/products/1"

response = requests.get(url, timeout=10)

print(response.status_code)
print(response.json())
print(response.json().get("title"))



if response.status_code == 200:
    product = response.json()
    print(product["title"])
    print(product["price"])
    print(product["stock"])
else:
    print(f"Request failed with status code: {response.status_code}")


