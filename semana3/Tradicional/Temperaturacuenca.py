# temperaturas_cuenca.py

def promedio_semanal(temperaturas):
    return sum(temperaturas) / len(temperaturas)

# Temperaturas aproximadas de Cuenca (°C) en una semana
temperaturas_cuenca = [14, 15, 13, 16, 14, 15, 14]

promedio = promedio_semanal(temperaturas_cuenca)

print("Temperaturas de la semana en Cuenca:", temperaturas_cuenca)
print("Promedio semanal de temperatura:", round(promedio, 2), "°C")
