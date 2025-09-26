edades = []

for i in range(20):
    edad = int(input(f"Ingrese edad de la persona {i+1}: "))
    edades.append(edad)

promedio = sum(edades) / len(edades)
joven = min(edades)

print(f"Promedio de edad: {promedio:.2f}")
print(f"La persona más joven tiene {joven} años")