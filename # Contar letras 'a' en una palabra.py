# Contar letras 'a' en una palabra
texto = input("Ingresa una palabra o frase: ")
contador = sum(1 for letra in texto.lower() if letra == "a")
print(f"La letra 'a' aparece {contador} veces.")
