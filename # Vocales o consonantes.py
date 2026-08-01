# Vocales o consonantes (termina con espacio)
texto = input("Ingresa una palabra o frase y termina con un espacio: ")
if not texto.endswith(" "):
    print("Debes terminar con un espacio.")
else:
    vocales = sum(1 for ch in texto.lower() if ch in "aeiouáéíóú")
    consonantes = sum(1 for ch in texto.lower() if ch.isalpha() and ch not in "aeiouáéíóú")
    print("Vocales:", vocales)
    print("Consonantes:", consonantes)
    