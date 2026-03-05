"""
Nombre: Julio César García Ockelmann
Fecha: 28/02/2026

Pseudocódigo:
1. Repetir mientras el usuario quiera
2. Pedir 5 notas con for
3. Sumar y calcular promedio
4. Mostrar resultado
5. Preguntar si desea repetir
"""

while True:
    suma = 0

    for i in range(1, 6):
        nota = float(input(f"Ingrese la nota {i}: "))
        suma += nota

    promedio = suma / 5
    print("El promedio es:", promedio)

    op = input("\n¿Desea calcular otro promedio? (s/n): ").strip().lower()
    if op != "s":
        print("Programa finalizado.")
        break