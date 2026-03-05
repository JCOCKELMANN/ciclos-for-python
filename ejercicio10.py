"""
Nombre: Julio César García Ockelmann
Fecha: 28/02/2026

Pseudocódigo:
1. Repetir mientras el usuario quiera
2. Pedir N productos
3. Pedir precio de cada producto con for
4. Sumar total
5. Mostrar total
6. Preguntar si desea repetir
"""

while True:
    N = int(input("¿Cuántos productos va a ingresar?: "))
    total = 0

    for i in range(1, N + 1):
        precio = float(input(f"Precio del producto {i}: "))
        total += precio

    print("\nTotal a pagar:", total)

    op = input("\n¿Desea hacer otra compra? (s/n): ").strip().lower()
    if op != "s":
        print("Programa finalizado.")
        break