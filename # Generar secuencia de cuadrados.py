# Generar secuencia de cuadrados (do-while)
while True:
    limite = int(input("¿Cuántos cuadrados quieres generar? "))
    if limite > 0:
        break
    print("Debe ser un número mayor que 0.")

contador = 1
while True:
    print(contador * contador)
    contador += 1
    if contador > limite:
        break
    