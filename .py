import math


class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años.")

def area_circulo():
    radio = float(input("Ingrese el radio del círculo: "))
    area = math.pi * (radio ** 2)
    print(f"El área del círculo es: {area:.2f}")

def sumar_numeros():
    total = 0
    while True:
        num = input("Ingrese un número (o 'fin' para terminar): ")
        if num.lower() == "fin":
            break
        total += float(num)
    print(f"La suma total es: {total}")


print("hola python")
#ingreso numero entero
edad=int(input("ingrese su edad"))
print("tienes",edad,"años")
#------
#ingrese numero decimal
altura=float(input("ingrese su aktura en metros(ej:1.70)"))
print("tu altura es:",altura,"mts")
#-------
#ingrese boleano (si/no),verdadero/falso)
respuesta=input("te gusta programar?(si/no):").lower()
if respuesta=="si":
    le_gusta_programar=True
else:
    le_gusta_programar=False
print("le gusta programar:",le_gusta_programar)
#-------
#ingrese una lista de numeros
entrada=input("ingrese varios numeros separados por comas")
numeros=[int(x)for x in entrada.split(",")]
print("lista de numeros:",numeros)
#-------
#ingreso de datos(lita)
entrada=input("ingrese nombre, edad y pais(separados por coma)")
nombre,edad,pais=entrada.split(",")
edad=int(edad)
print(f"\n nombre:{nombre},edad{edad},pais{pais}")

num = int(input("Ingrese un número del 1 al 10: "))
if num % 2 == 0:
    print("El número es par")
else:
    print("El número es impar")

persona1 = Persona("ho", 20)
persona1.saludar()

# Menú principal
while True:
    print("\n--- MENÚ ---")
    print("1. Calcular área de un círculo")
    print("2. Sumar números")
    print("3. Salir")

    opcion = input("Ingrese su opción: ")

    if opcion == "1":
        area_circulo()
    elif opcion == "2":
        sumar_numeros()
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida.")
