"""
Nombre: Julio César García Ockelmann
Fecha: 28/02/2026

Pseudocódigo:
1. Repetir mientras el usuario quiera
2. Pedir 10 números con for
3. Contar positivos, negativos y ceros
4. Mostrar resultados
5. Preguntar si desea repetir
"""

while True:
    positivos = 0
    negativos = 0
    ceros = 0

    for i in range(1, 11):
        numero = int(input(f"Ingrese el número {i}: "))

        if numero > 0:
            positivos += 1
        elif numero < 0:
            negativos += 1
        else:
            ceros += 1

    print("\nResultados:")
    print("Positivos:", positivos)
    print("Negativos:", negativos)
    print("Ceros:", ceros)

    op = input("\n¿Desea ingresar otros 10 números? (s/n): ").strip().lower()
    if op != "s":
        print("Programa finalizado.")
        break