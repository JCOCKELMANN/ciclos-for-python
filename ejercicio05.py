"""
Nombre: Julio César García Ockelmann
Fecha: 28/02/2026

Pseudocódigo:
1. Repetir mientras el usuario quiera
2. Pedir N
3. Sumar de 1 a N usando for
4. Mostrar resultado
5. Preguntar si desea repetir
"""

while True:
    N = int(input("Ingrese un número N: "))

    suma = 0
    for i in range(1, N + 1):
        suma += i

    print("La suma de 1 hasta", N, "es:", suma)

    op = input("\n¿Desea calcular otra suma? (s/n): ").strip().lower()
    if op != "s":
        print("Programa finalizado.")
        break