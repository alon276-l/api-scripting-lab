import requests

url= 'https://dummyjson.com/products/'

params={

         'limit':20,
         'skip':0

}

response=requests.get(url,params=params,timeout=10)

low_stock_count=0

if response.status_code==200:
    data=response.json()

    for product in  data["products"]:
        if product['stock']<30:

            product_info = (
            f"Title: {product['title']}\n"
            f"Price: {product['price']}\n"
            f"Stock: {product['stock']}\n"
)
            print(product_info)
            low_stock_count += 1
    print("Low stock products:", low_stock_count)
    print('Total products received:', len(data['products']))



