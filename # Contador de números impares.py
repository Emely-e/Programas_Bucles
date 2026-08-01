# Contador de números impares (do-while)
while True:
    valor = int(input("Ingresa un número entero (0 para terminar): "))
    if valor == 0:
        break
    if valor % 2 != 0:
        print(valor, "es impar.")
    else:
        print(valor, "no es impar.")
        