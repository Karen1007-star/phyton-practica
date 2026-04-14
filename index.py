a = "Hola mundo"
print(a)
x,y,z = "manzana","pera","uva"
print(x,y,z)

b=1
c=2
print(c+b)

## menores de 18
personas = [
    {"nombre": "Lucía", "edad": 15},
    {"nombre": "Mario", "edad": 20},
    {"nombre": "Sofía", "edad": 17}
]

def obtener_menores(personas):
    try:
        menores = [menor["nombre"] for menor in personas if menor["edad"]<18]
        return menores
    except KeyError as e:
        return "falta valores de :{e}"

print(obtener_menores(personas))

## pares
entrada = [1, 2, 2.5, 3, 4.0, "5"]
def pares(entrada):
    if type(pares) != "Number":
        return "no es un numero"
    try:
        return [par for par in entrada if type(par) is int and par % 2 == 0]
    except TypeError:
        return "falta datos"

print(pares(entrada))

## productos y disponibles
productos = [
    {"nombre": "Laptop", "stock": 5},
    {"nombre": "Mouse", "stock": 0},
    {"nombre": "Teclado", "stock": 3}
]

def disponibles(productos):
    try:
        nombres = [nom["nombre"] for nom in productos if nom["stock"]>0]
        return nombres
    except KeyError:
        return "Faltan datos"

print(disponibles(productos))

#API
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "Hola mundo"}

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"mensaje": "API funcionando 🚀"}

# map()
nums = [1,2,3,4]
def doble(nums):
    return [n * 2 for n in nums]

#filter
nums2 = [1,2,3,4]
def filtrar(nums2):
    # return [n%2==0 for n in nums2]
    return [n for n in nums2 if n%2==0]
#Objeto
user = {
  "name": "Karen",
  "age": 25
}

nombres = [u["name"] for u in user]

users = [
    {"name": "Karen", "age": 25},
    {"name": "Luis", "age": 30},
    {"name": "Ana", "age": 20}
]

def lista(users):
    return [u["name"] for u in user]

def mayores(users):
    return [u["age"] for u in user if u["age"]>21]

# usuarios
users = [
    {"name": "Karen", "age": 25},
    {"name": "Luis", "age": 30},
    {"name": "Ana", "age": 20}
]

def mayores_21_nombres(users):
    return [u["name"] for u in users if u["age"]>21]

def transformar(users):
    return [{"nombre": u["name"]} for u in users]