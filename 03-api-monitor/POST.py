from pydantic import BaseModel, Field

class Mensaje(BaseModel):
    texto: str
    prioridad: int
class Product(BaseModel):
    nombre: str
    precio: float
class Estudiantes(BaseModel):
    nombre: str = Field(min_length = 2, max_length = 30)
    edad: int = Field(ge = 5, le = 100)
#ge : mayor igual que (>=) y le: menor o giual que (<=)
class Usuario(BaseModel):
    nombre: str = Field(min_length = 2)
    password: str = Field(min_length = 7)
    edad: int = Field(ge = 18)
    