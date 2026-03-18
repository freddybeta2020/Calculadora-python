

historial = []

while True:
    print("\n --- CALCULADORA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    print("6. Ver historial de operaciones")
    
    opcion = input("Seleccione una opción (1-6): ")
    
    if opcion in ["1", "2", "3", "4"]:
        
        while True:
            
            try:
                num1 = float(input("Ingrese el primer número: "))                
                break
            except ValueError:
                print("Entrada no válida. Por favor, ingrese números válidos.")   
        while True:
            try:
                num2 = float(input("Ingrese el segundo número: "))
                break
            except ValueError:
                print("Entrada no válida. Por favor, ingrese números válidos.")    
      
        
        if opcion == "1":
            resultado = num1 + num2
            print(f"El resultado de la suma es: {resultado}")
            historial.append(f"Suma: {num1} + {num2} = {resultado}")
        elif opcion == "2":
            resultado = num1 - num2
            print(f"El resultado de la resta es: {resultado}")
            historial.append(f"Resta: {num1} - {num2} = {resultado}")
        elif opcion == "3":
            resultado = num1 * num2
            print(f"El resultado de la multiplicación es: {resultado}")
            historial.append(f"Multiplicación: {num1} * {num2} = {resultado}")
        elif opcion == "4":
            if num2 != 0:
                resultado = num1 / num2
                print(f"El resultado de la división es: {resultado}")
                historial.append(f"División: {num1} / {num2} = {resultado}")
            else:
                print("Error: No se puede dividir por cero.")
    elif opcion == "5":
        print("Saliendo de la calculadora. ¡Hasta luego!")
        break
    elif opcion == "6":
        if historial:
            print("\n --- HISTORIAL DE OPERACIONES ---")
            for operacion in historial:
                print(operacion)
        else:
            print("No hay operaciones en el historial.")
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")
        
        
