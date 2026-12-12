import requests

url = "https://dummyjson.com/products/"

params = {
    "limit": 5,
    "skip": 10
}

response= requests.get(url, params=params, timeout=10)  

if response.status_code == 200:
    data=response.json()
    for product in data["products"]:
        product_info=f"Title: {product['title']} \n Price: {product['price']} \n Stock: {product['stock']}"
        print(product_info)

    print('Total prods received:', len(data['products']))




url = "https://dummyjson.com/products/"

params = {
    "limit": 7,
    "skip": 15
}

response= requests.get(url, params=params, timeout=10)  

if response.status_code == 200:
    data=response.json()
    for product in data["products"]:
        product_info= f"Id:{product['id']} \n Title: {product['title']} \n Category:{product['category']}"
        print(product_info)

    print(f'Total prods:{len(data['products'])}')