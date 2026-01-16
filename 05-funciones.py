import os

def function():
    os.system("cls")
    print("IDGS803 - Desarrollo Web Profesional")

def function2(nombre):
    print("Hola",nombre)

def function3(num1,num2):
    suma=num1+num2
    return suma

function()
function2("Juan Perez")
resultado=function3(2,3)
print("El resultado de la suma es: ",resultado)

def main():
    function()
    function2("Juan Perez")
    resultado=function3(2,3)
    print("El resultado de la suma es: ",resultado)

#if __name__=="__main__":   Sirve para ejecutar a partir del main
#    print("Ejecutando el modulo 05-funciones.py")
#    main()