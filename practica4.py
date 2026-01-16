"""
pedir al usuario que ingrese 20 numeros repetidos, y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
tambien nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos entre pares e impares

[la lista de numeros]

5-2
2-3
3-3

pares: [2,8,4,6]
impares: [5,3,1,7,9]

"""

numeros = []
print("Ingresa 20 numeros:")

for i in range(20):
    print("Numero", i + 1, ":")
    num = int(input())
    numeros.append(num)
print("Primera lista:")
print(numeros)

lista_ordenada = numeros[:]
lista_ordenada.sort()
print("Lista ordenada:")
print(lista_ordenada)

print("Números que se repiten:")
contados = []
for n in numeros:
    if n not in contados:
        cantidad = numeros.count(n)
        if cantidad > 1:
            print(n,"-", cantidad)
        contados.append(n)

pares = []
impares = []
for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        if n not in impares:
            impares.append(n)

print("Pares:", pares)
print("Impares:", impares)