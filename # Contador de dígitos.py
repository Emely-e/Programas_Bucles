# Contador de dígitos
numero = input("Ingresa un número entero: ").strip()
if numero.startswith(("+", "-")):
    numero = numero[1:]
print("Cantidad de dígitos:", len(numero))
