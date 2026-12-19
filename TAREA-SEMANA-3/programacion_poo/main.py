
# JUAN JOSE QUINTO CHAVEZ 
# TAREA SEMANA 3
# PROGRAMA PRINCIPAL
# ==========================================

# Importamos la clase Mascota
from mascota import Mascota

# Mensaje de bienvenida
print("SISTEMA DE GESTION DE MASCOTAS")
print("REGISTRO DE DOS MASCOTAS")

# Creamos el primer objeto
print("\n--- PRIMERA MASCOTA ---")
nombre1 = input("Ingrese el nombre: ")
especie1 = input("Ingrese la especie: ")
edad1 = int(input("Ingrese la edad: "))

mascota1 = Mascota(nombre1, especie1, edad1)

# Creamos el segundo objeto
print("\n--- SEGUNDA MASCOTA ---")
nombre2 = input("Ingrese el nombre: ")
especie2 = input("Ingrese la especie: ")
edad2 = int(input("Ingrese la edad: "))

mascota2 = Mascota(nombre2, especie2, edad2)

# Mostramos la informacion de los objetos
print("\n===== RESULTADOS =====")

mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
