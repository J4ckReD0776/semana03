# Solicitar al usuario dos números enteros
num1 = int(input("Ingrese el primer número entero: "))
num2 = int(input("Ingrese el segundo número entero: "))

# Calcular el residuo de la división num1 entre num2
residuo = num1 % num2

# Calcular el promedio de los dos números
promedio = (num1 + num2) / 2

# Mostrar los resultados
print(f"El residuo de {num1} dividido entre {num2} es: {residuo}")
print(f"El promedio de {num1} y {num2} es: {promedio}")