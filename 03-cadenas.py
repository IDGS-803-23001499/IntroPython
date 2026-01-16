texto='desarrollo web profesional utl'

print(texto)
print(texto.lower())    #Convierte a minusculas una cadena de texto
print(texto.upper())    #Convierte a mayusculas una cadena de texto
print(texto.title())    #Convierte a mayuscula la inicial de cada palabra
print(texto.find("al"))     
print(texto.count("e"))

print(texto.replace("e","a"))

cadenaSeparada=texto.split(" ")
print(cadenaSeparada)
print(type(cadenaSeparada))

print(cadenaSeparada(3))