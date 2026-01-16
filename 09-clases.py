'''



'''


    # tambien se puede obtener un constructuor vacio
'''
    def __init__(self):
        # logica del constructor
'''

class OperasBas:

    num1 = 0
    num2 = 0
    resultado = 0


    def __init__(self, n1, n2):
        self.num1 = n1 
        self.num2 = n2

    def sumar(self):
        self.resultado = self.num1 + self.num2
        return self.resultado


def main():
    obj=OperasBas(5, 3)
    obj.sumar()


if __name__ == "__main__":
    main()

