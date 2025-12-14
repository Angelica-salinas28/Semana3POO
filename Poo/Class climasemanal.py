class ClimaSemanal:
    def __init__(self):
        self.temperaturas = []

    def ingresar_temperaturas(self):
        for i in range(7):
            temp = float(input(f"Ingrese la temperatura del día {i+1}: "))
            self.temperaturas.append(temp)

    def calcular_promedio(self):
        return sum(self.temperaturas) / len(self.temperaturas)

    def mostrar_resultado(self):
        promedio = self.calcular_promedio()
        print(f"El promedio semanal de temperatura es: {promedio:.2f} °C")

def main():
    print("Cálculo del promedio semanal del clima (POO)")
    clima = ClimaSemanal()
    clima.ingresar_temperaturas()
    clima.mostrar_resultado()

main()
