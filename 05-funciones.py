import os

def funcion1(): 
    os.system("clear")
    print("IDGS803 - Desarrollo Web Profesional")

def funcion2(nombre):
    print(f"Hola {nombre}, bienvenido al curso de Desarrollo Web Profesional")

def funcion3(a, b):
    suma = a + b
    print(f"La suma de {a} + {b} es igual a {suma}")

funcion1()
funcion2("Juan")
funcion3(5, 10)

