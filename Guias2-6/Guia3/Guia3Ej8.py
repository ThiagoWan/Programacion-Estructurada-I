# ==============================
# REPETITIVAS 8
# Censo provincial
# ==============================

total_personas = 0
cantidad_varones = 0
cantidad_mujeres = 0
varones_16_65 = 0
mayor_edad = -1
dni_mayor = None
sexo_mayor = None

while True:
    dni = int(input("Ingrese DNI (0 para terminar): "))
    if dni == 0:
        break

    edad = int(input("Ingrese edad: "))
    sexo = input("Ingrese sexo (M/F): ").upper()

    total_personas += 1

    if sexo == "M":
        cantidad_varones += 1
        if 16 <= edad <= 65:
            varones_16_65 += 1
    elif sexo == "F":
        cantidad_mujeres += 1

    if edad > mayor_edad:
        mayor_edad = edad
        dni_mayor = dni
        sexo_mayor = sexo

print(f"\nTotal de personas censadas: {total_personas}")
print(f"Cantidad de varones: {cantidad_varones}")
print(f"Cantidad de mujeres: {cantidad_mujeres}")

if cantidad_varones > 0:
    porcentaje = (varones_16_65 / cantidad_varones) * 100
    print(f"Porcentaje de varones entre 16 y 65 años: {porcentaje:.2f}%")

print(f"La persona de mayor edad es DNI {dni_mayor}, Sexo: {sexo_mayor}, Edad: {mayor_edad}")