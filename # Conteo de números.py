# Conteo de números (mayores, menores, iguales a cero)
cantidad = int(input("¿Cuántos números vas a ingresar? "))
mayores = menores = ceros = 0

for i in range(cantidad):
    valor = float(input(f"Ingresa el número {i + 1}: "))
    if valor > 0:
        mayores += 1
    elif valor < 0:
        menores += 1
    else:
        ceros += 1

print("Mayores a cero:", mayores)
print("Menores a cero:", menores)
print("Iguales a cero:", ceros)
