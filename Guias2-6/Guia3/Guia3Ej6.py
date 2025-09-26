menor_tiempo = None
vehiculo_ganador = None

for i in range(1, 13):
    vehiculo = input(f"Ingrese número de vehículo {i}: ")
    tiempo = float(input("Ingrese tiempo en segundos: "))

    if menor_tiempo is None or tiempo < menor_tiempo:
        menor_tiempo = tiempo
        vehiculo_ganador = vehiculo

print(f"\nEl vehículo ganador es {vehiculo_ganador} con un tiempo de {menor_tiempo} segundos.")