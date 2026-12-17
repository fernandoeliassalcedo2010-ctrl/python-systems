from fastapi import FastAPI # abrir la caja de herramientas y de ello tarer al APIs
from fastapi import HTTPException

from fastapi import Form
from POST import Mensaje, Product, Estudiantes, Usuario
from auth import crear_token, verificar_password, hashear_password
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from jose import JWTError, jwt

import psutil
import sqlite3
import datetime
import psycopg2
import os


DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://admin:password@db:5432/monitoreo")


# Creamos la aplicación (el mesero)
app = FastAPI()

# Ruta 1: La página de inicio (solo para saludar)
@app.get("/")
def inicio():
    return {"Hola usuario , este programa esta funcioanndo"}

# Ruta 2: El monitor del sistema
@app.get("/status")
def obtener_estado():
    # psutil lee el hardware real de tu PC
    uso_cpu = psutil.cpu_percent(interval=1)
    uso_ram = psutil.virtual_memory().percent
    uso_disco = psutil.disk_usage('/').percent
    
    # Devolvemos los datos en formato JSON
    return {
        "cpu": uso_cpu,
        "ram": uso_ram,
        "disco": uso_disco
    }



@app.get("/disco")
def estado_disco():
    uso_disco = psutil.disk_usage('/').percent

    return {
        "disco_porcentaje" :uso_disco
    }

@app.get("/suma/{a}/{b}/{mensaje}")
def suma_de_valores(a : int, b : int, mensaje : str):
    resultado = a + b
    return {"resultado matematico " : resultado,
            "mensaje personalizado" : mensaje}

@app.get("/alerta/{uso_de_cpu}/{mensaje}")
def estado_del_cpu(uso_de_cpu : int, mensaje : str):
    if uso_de_cpu > 80:
        return {"estado": "CRITICAL", mensaje: "¡Cuidado, CPU al límite!"}
    elif uso_de_cpu <80:
        return {"estado": "OK", mensaje: "Todo normal"}
    else:
        return {"estado" : "DEBUG" , mensaje : "no definido"}
    
@app.get("/clima/{grados}")
def cantidad_de_Calor(grados : int):
    if grados >30:
        return {"estado": "Calor extremo", "recomendacion": "Tomar agua"}
    elif 15 >= grados >=30:
        return {"estado": "Temperatura agradable", "recomendacion": "Disfrutar"}
    else:
        return {"estado": "Hace frío", "recomendacion": "Abrigarse"}

@app.post("/registrar/{nombre}/{edad}")
def usuario_datos_ejemplo(nombre : str, edad : int):
    if edad  >= 18:
        return {"mensaje": f"usuario {nombre} registrado","estado" : "mayor de edad"}
    else:
        return {"mensaje": f"Usuario {nombre} registrado", "estado": "menor de edad"}


    
@app.get("/guardar_estado")
def guardar_estado():
    uso_cpu = psutil.cpu_percent(interval=1)
    

    try:
        conexion = psycopg2.connect(DATABASE_URL)
        cursor =conexion.cursor()

        conexion.commit()
        cursor.close()
        conexion.close()
        return{"mensaje": "¡Estado guardado en PostgreSQL!"}
    except psycopg2.OperationalError:

        return{"error": "La base de datos está apagada. Por favor, enciéndela."}

    except Exception as e:
        return {"error": f"Ocurrió un error: {str(e)}"}

@app.get("/evaluar_servidor/{nombre}/{cpu}/{ram}")
def evaluar_servidor(nombre : str, cpu : int , ram : int):
    if cpu >80 and ram > 80:
        return {"servidor": nombre, "estado": "CRITICAL"}
    elif cpu > 80 or ram > 80:
        return {"servidor": nombre, "estado": "WARNING"}
    else:
        return {"servidor": nombre, "estado": "OK"}
    


@app.get("/guardar_datos")
def guardar_datos():


    uso_cpu = psutil.cpu_percent(interval= 1)
    fecha_actual = str(datetime.datetime.now())


    conexion = sqlite3.connect("historial.db")
    cursor = conexion.cursor()

    cursor.execute("INSERT INTO registros (fecha, cpu) VALUES (?, ?)", (fecha_actual, uso_cpu))

    conexion.commit()
    conexion.close()


    return {"mensaje": "¡Estado guardado exitosamente en la base de datos!"}

@app.get("/historial")
def ver_historial():
    conexion = sqlite3.connect("historial.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM  registros")
    datos = cursor.fetchall()

    conexion.close()

    return {"Historial" : datos}

@app.get("/regiistar_nombre/{nombre}/{password}")
def registar_nombres(nombre : str, password: str):
    if len(nombre) <3 and len(password) < 7:
        return {"error": "El nombre es demasiado corto y tambien la contraseña"}
    elif len(nombre) >=3 and len(password) < 7:
        return {"aviso_1":"Nombre correcto , excepto la contraseña (falta digitos)"}
    elif len(nombre) <3 and len(password) >= 7:
        return {"aviso_2" : "Nombre incompleto (falta mas digitos), excepto la contraseña esta adecuado"}
    else:
        return {"mensaje": "nombre de usuario ascedido"}
    

@app.post("/enviar_mensaje")
def recibir_mensaje(mensaje: Mensaje):
    # FastAPI ya validó que 'texto' sea string y 'prioridad' un número
    return {
        "estado": "recibido",
        "texto_guardado": mensaje.texto,
        "nivel": mensaje.prioridad
    }
@app.post("/registrar_producto/")
def escribir_producto(producto:Product):
    if producto.precio <0:
        return {"error"}
    #cuando hay funciones ,jamas pongas else, ya que afecta a lo de abajo
    return {
    "estado": "recibido",
    "producto": producto.nombre,
    "Lo-que_cuesta": producto.precio
    }

@app.post("/registrar_estudiante")
def inscribir_estudiante(estudiantes:Estudiantes):
    return{"mensaje": f"Estudiante {estudiantes.nombre} de edad: {estudiantes.edad} registrado"}

@app.post("/registro_completo")
def escribir_usuario(usuario:Usuario):
    try:
        conexion = psycopg2.connect(DATABASE_URL)
        cursor =conexion.cursor()

        cursor.execute("INSERT INTO registros (cpu) VALUES (%s)", (len(usuario.nombre),))
        conexion.commit()
        cursor.close()
        conexion.close()

        return {"mensaje": f"usuario {usuario.nombre} de {usuario.edad} años registrados en PostgreSQL"}
    except psycopg2.OperationalError:
        return{"error": "Base de datos apagada . No se pudo resgistrar"}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    if password != "12345678":
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    token = crear_token({"sub": username})
    return {"access_token": token, "token_type": "bearer"}
@app.get("/perfil")
def perfil(token : str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, "mi_clave_super_secreta_123", algorithms=["HS256"])
        usuario = payload.get("sub")
        if usuario is None:
            raise HTTPException(status_code=401, detail="Token inválido")
        return{"mensaje": f"Bienvenido, {usuario}.Esta es su informacion privada"}
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")

