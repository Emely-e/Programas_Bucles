# Números divisibles por 3 y 5
limite = int(input("Ingresa el límite máximo del rango (por ejemplo 100): "))

if limite < 1:
    print("Debes ingresar un número mayor que 0.")
else:
    div3 = [n for n in range(1, limite + 1) if n % 3 == 0]
    div5 = [n for n in range(1, limite + 1) if n % 5 == 0]

    print("Divisibles por 3:", div3)
    print("Divisibles por 5:", div5)
