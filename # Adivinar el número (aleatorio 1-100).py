# Adivinar el número (aleatorio 1-100)
import random

secreto = random.randint(1, 100)
intentos = 0

while True:
    intento = int(input("Adivina el número (1-100): "))
    intentos += 1
    if intento < secreto:
        print("Más alto.")
    elif intento > secreto:
        print("Más bajo.")
    else:
        print(f"¡Correcto! Lo adivinaste en {intentos} intentos.")
        break