'''
Operacion de multiplicacion de a x b utilizando sumas 
a = 3
b = 4 
salida 3+3+3+3=12
'''

num1 = 3
num2 = 4 
salida = ''

while num2 > 1:
    num1 += 3
    num2 -= 1
    salida += '3+'

print(salida + '3=' + str(num1))