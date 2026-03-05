"""
Nombre: Julio César García Ockelmann
Fecha: 28/02/2026

Pseudocódigo:
1. Iniciar un ciclo que se repita mientras el usuario quiera continuar
2. Pedir un número al usuario
3. Mostrar su tabla de multiplicar del 1 al 10 usando for
4. Preguntar si desea ingresar otro número
5. Si responde "s", repetir
6. Si responde "n", terminar el programa
"""

continuar = "s"

while continuar.lower() == "s":

    numero = int(input("Ingrese un número para ver su tabla de multiplicar: "))

    print("\nTabla del", numero)

    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")

    continuar = input("\n¿Desea ingresar otro número? (s/n): ")

print("Programa finalizado.")