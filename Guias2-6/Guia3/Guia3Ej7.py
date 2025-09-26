cantidad_tenis = 0
cantidad_futbol = 0
total_edades = [0, 0, 0, 0, 0]  # Suma de edades por deporte
cantidad_por_deporte = [0, 0, 0, 0, 0]  # Contadores por deporte

n = int(input("Ingrese cantidad de socios: "))

for i in range(n):
    numero = input(f"Ingrese número de socio {i+1}: ")
    edad = int(input("Ingrese edad: "))
    deporte = int(input("Ingrese deporte (1=Tenis, 2=Rugby, 3=Voley, 4=Hockey, 5=Fútbol): "))

    if deporte == 1:
        cantidad_tenis += 1
    if deporte == 5:
        cantidad_futbol += 1

    total_edades[deporte-1] += edad
    cantidad_por_deporte[deporte-1] += 1

print(f"\nCantidad de socios que practican tenis: {cantidad_tenis}")
print(f"Cantidad de socios que practican fútbol: {cantidad_futbol}")

for i in range(5):
    if cantidad_por_deporte[i] > 0:
        promedio = total_edades[i] / cantidad_por_deporte[i]
        print(f"Promedio de edad en deporte {i+1}: {promedio:.2f}")