print("\nCalculadora")
while True:
    try:
        numero1 = float(input("\nIngrese el primer numero: "))
    except ValueError:
        print("Error: Por favor, ingrese un numero valido.")
        continue

    while True:
        try:
            numero2 = float(input("Ingrese el segundo numero: "))
            break
        except ValueError:
            print("Error: Por favor, ingrese un numero valido.")
            continue

    while True:
        print("\nSeleccione la operacion a realizar: ")
        print("1. Suma ( + )")
        print("2. Resta ( - )")
        print("3. Multiplicacion ( * )")
        print("4. Division ( / )")
        try:
            operacion = input("Ingrese el numero de la operacion (1-4): ")
        except ValueError:
            print("Error: Por favor, ingrese un numero valido.")
            continue

        if operacion == "1":
            resultado = numero1 + numero2
            resultado = round(resultado, 2)
            print(f"\nEl resultado de la suma es: {resultado}")
            break
        elif operacion == "2":
            resultado = numero1 - numero2
            resultado = round(resultado, 2)
            print(f"\nEl resultado de la resta es: {resultado}")
            break
        elif operacion == "3":
            resultado = numero1 * numero2
            resultado = round(resultado, 2)
            print(f"\nEl resultado de la multiplicacion es: {resultado}")
            break
        elif operacion == "4":
            if numero2 != 0:
                resultado = numero1 / numero2
                resultado = round(resultado, 2)
                print(f"\nEl resultado de la division es: {resultado}")
                break
            else:
                print("Error: No se puede dividir entre cero.")
                break
        else:
            print(
                "Operacion no valida. Por favor, seleccione una operacion valida (1-4)."
            )
    break
