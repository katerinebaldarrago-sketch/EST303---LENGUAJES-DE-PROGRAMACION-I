try:
    n = int(input("Ingresa un número entero: "))
    
    print(f"\n--- Tabla de multiplicar del {n} ---")
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
        
except ValueError:
    print("Por favor, ingresa un número entero válido.")
