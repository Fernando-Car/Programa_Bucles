# Calculadora Básica
while True:
    print("\n=== CALCULADORA ===")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    op = int(input("Opción: "))

    if op == 5:
        print("Programa terminado.")
        break

    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))

    match op:
        case 1:
            print("Resultado:", a + b)

        case 2:
            print("Resultado:", a - b)

        case 3:
            print("Resultado:", a * b)

        case 4:
            if b != 0:
                print("Resultado:", a / b)
            else:
                print("Error: división por cero")

        case _:
            print("Opción no válida")

    resp = input("¿Desea continuar? (s/n): ").lower()

    if resp == "n":
        print("Programa terminado.")
        break