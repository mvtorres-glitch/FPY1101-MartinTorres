def validar_temperatura(orden):
    while True:
        try:
            temperatura = float(input(f"Ingrese la temperatura para el orden {orden}: "))
            return temperatura
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número válido.")

def calcular_promedio(lista_temperaturas):
    return sum(lista_temperaturas) / len(lista_temperaturas)

def obtener_alerta(promedio):
    if promedio < 10:
        return "Alerta: La temperatura promedio es demasiado baja."
    elif promedio <= 10 or promedio <= 25:
        return "La temperatura promedio es adecuada."
    else:
        return "Alerta: La temperatura promedio es demasiado alta."
    
temperaturas = []
print("Sistema de Gestion de Temperaturas")

for i in range(1, 6):
    temperatura = validar_temperatura(i)
    temperaturas.append(temperatura)

promedio = calcular_promedio(temperaturas)
alerta = obtener_alerta(promedio)

temperatura_maxima = max(temperatura)
temperatura_minima = min(temperatura)

print("\n --- Reporte Final ---")
print(f"Temperaturas ingresadas: {temperaturas}")
print(f"Temperatura mas baja: {temperatura_minima}")
print(f"Temperatura mas alta: {temperatura_maxima}")
print(f"Promedio de temperaturas: {promedio}°C")
print(alerta)
