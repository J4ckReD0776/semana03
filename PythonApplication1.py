# Función para calcular área y perímetro de un rectángulo
def calcular_area_perimetro(base, altura):
    area = base * altura
    perimetro = 2 * (base + altura)
    return area, perimetro
# Solicitar al usuario la base y la altura
b = float(input("Ingrese la base del rectángulo: "))
h = float(input("Ingrese la altura del rectángulo: "))
# Calcular área y perímetro
A, P = calcular_area_perimetro(b, h)
# Mostrar resultados
print(f"El área del rectángulo es: {A}")
print(f"El perímetro del rectángulo es: {P}")