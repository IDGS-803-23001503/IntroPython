'''

    pedir un numero dque ingrese 20 numeros repetidos y sin repetir
    los alamcene en unaa lsita y luego muestre la lista ordenada de menor a mayou
    tambien nos diga cuantos son petidos y cuatoas veces se repeitieron
    separalos entre pareales e impares 

'''

numeros = []
cantidad = 0
diferente = 0
impares = []
pares = []
repetidos = []

for i in range(20):
    num = int(input("Ingrese un número: "))
    numeros.append(num)
    
print(numeros)

for numero in set(numeros):
    cantidad = numeros.count(numero)
    repetidos.append((numero, cantidad))
    if numero % 2 != 0:
        diferente += 1
        impares.append(numero)
    else:
        pares.append(numero)

print(cantidad)
print("Números ordenados de menor a mayor:", sorted(numeros))
print("Cantidad de números pares ingresados:", diferente)
print("Cantidad impares: ", 20 - diferente)
print("Números y sus repeticiones:", repetidos)
print("Números impares:", impares)
print("Números pares:", pares)
