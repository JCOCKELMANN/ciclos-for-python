"""
Nombre: Julio César García Ockelmann
Fecha: 28/02/2026

Pseudocódigo:
1. Repetir mientras el usuario quiera
2. Pedir palabra
3. Recorrer letras con for y contar vocales
4. Mostrar resultado
5. Preguntar si desea repetir
"""

while True:
    palabra = input("Ingrese una palabra: ").strip()
    contador = 0

    for letra in palabra:
        if letra.lower() in "aeiou":
            contador += 1

    print("Cantidad de vocales:", contador)

    op = input("\n¿Desea ingresar otra palabra? (s/n): ").strip().lower()
    if op != "s":
        print("Programa finalizado.")
        break