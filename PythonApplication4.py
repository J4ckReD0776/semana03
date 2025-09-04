# Solicitar al usuario dos números enteros
num1 = int(input("Ingrese el primer número entero: "))
num2 = int(input("Ingrese el segundo número entero: "))

# Calcular suma, resta y multiplicación
suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2

# Calcular división, verificando que el divisor no sea cero
if num2 != 0:
    division = num1 / num2
else:
    division = None

# Mostrar los resultados

print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Multiplicación: {multiplicacion}")
if division is not None:
    print(f"División: {division}")
else:
    print("División: No se puede dividir entre cero.")