'''
    pedir un numero al usuario mostrar la tabla de miltuplicar de ese numero
'''

numero = int(input("Ingrese un numero para mostrar su tabla de multiplicar: "))

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")

