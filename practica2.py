"""
Realizar un programa que nos permita realizar las operaciones básicas +,-,*,/
utilizando una funcion para cada operacion y pedir los dos parámetros, lo primero 
que se visualizara será el menú.

1. Suma
2. Resta
3. Multiplicar
4. Dividir
5. Salir
OPCION:
Luego de realizar la operacion se debe mostrar el resultado y regresar al menú

"""
import os

def suma(a,b):
    return a+b

def resta(a,b):
    return a-b

def multiplicar(a,b):
    return a*b

def dividir(a,b):
    return a/b

def menu():
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

def main():
    opcion=0
    
    while opcion!=5:
        os.system("cls")
        menu()
        opcion=int(input("OPCION: "))

        if opcion>=1 and opcion<=4:
            num1=int(input("Ingrese un numero: "))
            num2=int(input("Ingrese otro numero: "))
        
        if opcion==1:
            resultado=suma(num1,num2)
            print("Resultado",resultado)
        
        elif opcion==2:
            resultado=resta(num1,num2)
            print("Resultado",resultado)

        elif opcion==3:
            resultado=multiplicar(num1,num2)
            print("Resultado",resultado)

        elif opcion==4:
            resultado=dividir(num1,num2)
            print("Resultado",resultado)

        elif opcion==5:
            print("Fin del programa")

        else:
            print("Opcion invalida")

        os.system("pause")

if __name__ == "__main__":
    main()