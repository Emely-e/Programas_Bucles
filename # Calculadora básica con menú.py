# Calculadora básica con menú (continuar/salir)
def calculadora():
    while True:
        print("\n--- CALCULADORA BÁSICA ---")
        print("1. Sumar")        if __name__ == "__main__":
            calculadora()
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")
        
        opcion = input("Elige una opción (1-5): ").strip()
        
        if opcion == '5':
            print("¡Hasta luego!")
            break
            
        if opcion in ['1', '2', '3', '4']:
            try:
                print("Ahora ingresa los dos números para la operación:")
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
            except ValueError:
                print("Error: Ingresa únicamente valores numéricos.")
                continue
                
            if opcion == '1':
                print(f"Resultado: {num1} + {num2} = {num1 + num2}")
            elif opcion == '2':
                print(f"Resultado: {num1} - {num2} = {num1 - num2}")
            elif opcion == '3':
                print(f"Resultado: {num1} * {num2} = {num1 * num2}")
            elif opcion == '4':
                if num2 != 0:
                    print(f"Resultado: {num1} / {num2} = {num1 / num2}")
                else:
                    print("Error: División entre cero no permitida.")
        else:
            print("Opción inválida. Por favor, selecciona un número del 1 al 5.")

if __name__ == "__main__":
    calculadora()

