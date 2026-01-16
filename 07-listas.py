'''
    una lista es una secuencia de elementos.
    se crea con corchetes []
'''

lista=['Dario', 33, 9, 5, True, 'German, 20.8']

# ejemplos de acceso a elementos de la lista
print(lista)
# 
print(lista[:])
#
print(lista[2])
#
print(lista[-1])
#
print(lista[1:3])
#
print(lista[2:])

# agregar un elemento al final de la lista
lista.append('Nuevo elemento')
print(lista)

# otra forma de insertar otro elemento en la lista
# aqui se asigna en que posicion se quiere agregar el elemento
lista.insert(1, 'Elemento insertado')
print(lista)

# eliminar un elemento de la lista
lista.remove(9)
print(lista)

# elimina el ultimo elemento
lista.pop() 
print(lista)

lista2=['Ana', 25, False]
lista3=lista+lista2
print(lista3)

# repetir una lista por el operador *b  
print(lista*4)

# obtener la longitud de una lista
lista4=[1,2,3,4,5,6,7,8,9,10]
print(len(lista4))

# ordenar una lista
lista4.sort()
print(lista4)


