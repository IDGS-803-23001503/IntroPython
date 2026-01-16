'''
    reaizar un programa que nos permita realizar las operaciones basicas utilizanod una funcion para cada operacion y pedir los parametros, lo primero que se visualizara sera el menu
    1. suma 
    2. resta
    3. multiplicacion
    4. division
    5. salir
    Opcion:
    Luego de realizar operacion se debera mostrar el menu nuevamente hasta que se seleccione la opcion de salir
'''

import os



def suma():
    print("Suma de dos numeros")
    print ("Ingrese el primer numero:")
    a = int(input())
    print ("Ingrese el segundo numero:")
    b = int(input())
    return a + b   

def resta():
    print("Resta de dos numeros")
    print ("Ingrese el primer numero:")
    a = int(input())
    print ("Ingrese el segundo numero:")
    b = int(input())
    return a - b

def multiplicacion():
    print("Multiplicacion de dos numeros")
    print ("Ingrese el primer numero:")
    a = int(input())
    print ("Ingrese el segundo numero:")
    b = int(input())
    return a * b

def division():
    print("Division de dos numeros")
    print ("Ingrese el primer numero:")
    a = int(input())
    print ("Ingrese el segundo numero:")
    b = int(input())
    return a / b

def salir():
    print("Saliendo del programa...")

def main():

    os.system("clear")

    print ("Menu de Operaciones Basicas")
    print ("1. Suma")
    print ("2. Resta")
    print ("3. Multiplicacion")
    print ("4. Division")
    print ("5. Salir")
    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        print(suma())
        main()
    elif opcion == 2:
        print(resta())
        main()
    elif opcion == 3:
        print(multiplicacion())
        main()
    elif opcion == 4:
        print(division())
        main()
    elif opcion == 5:
        salir()
    else:
        print("Opcion no valida, por favor seleccione una opcion del 1 al 5")

if __name__ == "__main__":
    main()
    