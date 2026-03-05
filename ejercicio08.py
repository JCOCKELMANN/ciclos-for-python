"""
Nombre: Julio César García Ockelmann
Fecha: 28/02/2026

Pseudocódigo:
1. Repetir mientras el usuario quiera
2. Pedir N
3. Dibujar escalera con for
4. Preguntar si desea repetir
"""

while True:
    N = int(input("Ingrese un número N: "))

    for i in range(1, N + 1):
        print("*" * i)

    op = input("\n¿Desea dibujar otra escalera? (s/n): ").strip().lower()
    if op != "s":
        print("Programa finalizado.")
        break