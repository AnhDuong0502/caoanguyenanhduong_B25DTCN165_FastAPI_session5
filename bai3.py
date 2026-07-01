from fastapi import FastAPI, HTTPException


products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000},
]

app = FastAPI()


@app.get("/products")
def get_product(keyword: str = None, max_price: float = 0):
    result = products
    if keyword:
        lst = []
        for product in result:
            if product["name"] == keyword:
                lst.append(product)

        result = lst
    if max_price:
        lst = []
        for product in result:
            if product["price"] <= max_price:
                lst.append(product)

        result = lst

    return result
