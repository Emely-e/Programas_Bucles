# Factorial de un número
n = int(input("Ingresa un número entero para calcular su factorial: "))
if n < 0:
    print("No existe factorial para números negativos.")
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    print(f"El factorial de {n} es {factorial}.")
    