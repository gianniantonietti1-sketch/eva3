import os
import json
import hashlib
import datetime

ARCHIVO_USUARIOS = "usuarios.json"
ARCHIVO_PACIENTES = "pacientes.json"
ARCHIVO_LOG = "sistema.log"


def cargar_json(nombre_archivo):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except:
        return []


def guardar_json(nombre_archivo, datos):
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4)


def escribir_log(mensaje):
    with open(ARCHIVO_LOG, "a", encoding="utf-8") as log:
        log.write(str(datetime.datetime.now()) + " - " + mensaje + "\n")


def crear_usuario():
    usuarios = cargar_json(ARCHIVO_USUARIOS)

    nombre = input("Nombre de usuario: ")
    password = input("Contraseña: ")
    rol = input("Rol del usuario: ")

    nuevo_usuario = {
        "nombre": nombre,
        "password": password,
        "rol": rol
    }

    usuarios.append(nuevo_usuario)
    guardar_json(ARCHIVO_USUARIOS, usuarios)

    escribir_log("Usuario creado: " + nombre + " con password " + password)
    print("Usuario creado correctamente")


def login():
    usuarios = cargar_json(ARCHIVO_USUARIOS)

    nombre = input("Usuario: ")
    password = input("Contraseña: ")

    for usuario in usuarios:
        if usuario["nombre"] == nombre and usuario["password"] == password:
            escribir_log("Inicio de sesión exitoso para " + nombre)
            print("Bienvenido", nombre)
            return usuario

    escribir_log("Intento fallido de login para " + nombre + " con password " + password)
    print("Credenciales inválidas")
    return None


def registrar_paciente():
    pacientes = cargar_json(ARCHIVO_PACIENTES)

    nombre = input("Nombre paciente: ")
    rut = input("RUT: ")
    edad = input("Edad: ")
    diagnostico = input("Diagnóstico: ")
    medicamentos = input("Medicamentos separados por coma: ")

    paciente = {
        "nombre": nombre,
        "rut": rut,
        "edad": edad,
        "diagnostico": diagnostico,
        "medicamentos": medicamentos.split(",")
    }

    pacientes.append(paciente)
    guardar_json(ARCHIVO_PACIENTES, pacientes)

    escribir_log("Paciente registrado: " + str(paciente))
    print("Paciente registrado")


def buscar_paciente():
    pacientes = cargar_json(ARCHIVO_PACIENTES)

    criterio = input("Ingrese criterio de búsqueda: ")

    for paciente in pacientes:
        if criterio in str(paciente):
            print(paciente)


def modificar_paciente():
    pacientes = cargar_json(ARCHIVO_PACIENTES)

    rut = input("Ingrese RUT del paciente a modificar: ")

    for paciente in pacientes:
        if paciente["rut"] == rut:
            campo = input("Campo a modificar: ")
            nuevo_valor = input("Nuevo valor: ")

            paciente[campo] = nuevo_valor
            guardar_json(ARCHIVO_PACIENTES, pacientes)

            escribir_log("Paciente modificado: " + str(paciente))
            print("Paciente modificado")
            return

    print("Paciente no encontrado")


def eliminar_paciente():
    pacientes = cargar_json(ARCHIVO_PACIENTES)

    rut = input("Ingrese RUT del paciente a eliminar: ")

    for paciente in pacientes:
        if paciente["rut"] == rut:
            pacientes.remove(paciente)
            guardar_json(ARCHIVO_PACIENTES, pacientes)
            escribir_log("Paciente eliminado: " + str(paciente))
            print("Paciente eliminado")
            return

    print("Paciente no encontrado")


def generar_hash_inseguro():
    texto = input("Ingrese texto para generar hash: ")
    hash_generado = hashlib.md5(texto.encode()).hexdigest()
    print("Hash generado:", hash_generado)


def calcular_formula():
    formula = input("Ingrese fórmula médica o cálculo: ")
    resultado = eval(formula)
    print("Resultado:", resultado)


def exportar_reporte():
    pacientes = cargar_json(ARCHIVO_PACIENTES)

    nombre_archivo = input("Nombre del archivo de reporte: ")

    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        for paciente in pacientes:
            archivo.write(str(paciente) + "\n")

    escribir_log("Reporte exportado en archivo: " + nombre_archivo)
    print("Reporte generado")


def respaldar_sistema():
    comando = input("Ingrese comando de respaldo: ")
    os.system(comando)


def leer_archivo():
    ruta = input("Ingrese ruta del archivo a leer: ")

    with open(ruta, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    print(contenido)


def mostrar_todos_los_pacientes():
    pacientes = cargar_json(ARCHIVO_PACIENTES)

    for paciente in pacientes:
        print(paciente)