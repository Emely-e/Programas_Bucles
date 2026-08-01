# Generar secuencia aritmética (do-while)
inicio = float(input("Ingresa el primer término: "))
razon = float(input("Ingresa la razón: "))
cantidad = int(input("¿Cuántos términos quieres generar? "))

i = 0
while True:
    termino = inicio + i * razon
    print(termino)
    i += 1
    if i >= cantidad:
        break
    