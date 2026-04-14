from fastapi import FastAPI

app = FastAPI()

# "Base de datos"
users = [
    {"name": "Karen", "age": 25},
    {"name": "Luis", "age": 30},
    {"name": "Ana", "age": 20}
]

# Tu función corregida
def transformar(users):
    return [
        {"nombre": u["name"]}
        for u in users
        if u["age"] > 21
    ]

# Endpoint
@app.get("/users/mayores")
def get_users_mayores():
    return transformar(users)

# Endpoint HOLA KAREN
@app.get("/saludo/{nombre}")
def saludo(nombre: str):
    return {"mensaje":f"hola {nombre}"}

@app.post("/users")
def crear_user(user: dict):
    return user

@app.get("/users")
def listar_users():
    return users
