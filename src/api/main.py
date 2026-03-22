from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int


class UserCreate(BaseModel):
    name: str


app = FastAPI()



@app.get("/products", status_code=200)
def get_products(limit: int = 10, offset: int = 0):
    products = [
        {"id": 1, "name": "Ноутбук", "price": 50000},
        {"id": 2, "name": "Мышь", "price": 1500}
    ]
    return products[offset: offset + limit]


@app.get("/products/{products_id}", status_code=200)
def get_product(product_id: int):
    products = {
        1: {"id": 1, "name": "Ноутбук", "price": 50000},
        2: {"id": 2, "name": "Мышь", "price": 1500}
    }
    if product_id in products:
        return products[product_id]
    raise HTTPException(404, f"Товар с id={product_id} не найден.")


@app.post("/orders", status_code=201)
def order_create(order: OrderCreate):
    return {
        "id": 1,
        "user_id": order.user_id,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "message": "Заказ создан"
    }


@app.get("/users", status_code=200)
def get_users():
    return [
        {"id": 1, "name": "Дмитрий"}
    ]


@app.get("/users/{user_id}", status_code=200)
def get_user(user_id: int):
    users = {1: {"id": 1, "name": "Дмитрий"}}
    if user_id in users:
        return users[user_id]
    raise HTTPException(404, f"Пользователь с id={user_id} не найден.")


@app.post("/users", status_code=201)
def order_create(user: UserCreate):
    return {
        "id": 2,
        "name": user.name
    }