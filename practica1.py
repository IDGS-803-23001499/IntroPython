# Operacion de multiplicacion a x b, pero utilizando suma
# ejemplo de salida  3+3+3+3=12
a = 5
b = 6

resultado = 0
contador = 0
operacion = ""

while contador < b:
    resultado += a
    operacion += str(a)
    if contador < b - 1:
        operacion += "+"
    contador += 1
print(operacion + "=" + str(resultado))

