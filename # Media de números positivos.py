# Media de números positivos (termina con negativo)
suma = 0
cantidad = 0

print("Introduce números positivos (un negativo para terminar):")

while True:
    numero = float(input("> "))
    if numero < 0:
        break # Sale del ciclo si es negativo
    suma += numero
    cantidad += 1

if cantidad > 0:
    media = suma / cantidad
    print(f"La media de los números positivos es: {media}")
else:
    print("No introdujiste ningún número positivo.")
    