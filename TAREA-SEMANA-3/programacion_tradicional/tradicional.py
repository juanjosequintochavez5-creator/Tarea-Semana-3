
# JUAN JOSE QUINTO CHAVEZ
# TAREA SEMANA 3
# PROGRAMACION TRADICIONAL
# Sistema de gestion de mascotas

# Funcion para registrar los datos de una mascota
def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")

    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion
def mostrar_informacion(nombre, especie, edad):
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
    print("====================================")


# Programa principal
print("SISTEMA DE GESTION DE MASCOTAS")

# Registramos una mascota
nombre, especie, edad = registrar_mascota()

# Mostramos los datos registrados
mostrar_informacion(nombre, especie, edad)
