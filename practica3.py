"""
Pedir un numero al usuario
mostrar la tabla de multiplicar al numero
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
.
.
7 x 10 = 70
"""
num1=int(input("Ingrese un numero: "))
for i in range(1, 11):
    print(num1, "x", i, "=", num1 * i)