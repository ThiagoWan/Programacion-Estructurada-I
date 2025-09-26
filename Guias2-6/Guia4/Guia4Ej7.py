patentes = []
choferes = []
tipos_carga = []
horas = []

contador_te = 0  # Contador de camiones que transportan té

for i in range(30):  # 30 camiones fijos
    print(f"\n--- Camión {i+1} de 30 ---")
    patente = input("Ingrese patente del camión: ")
    chofer = input("Ingrese nombre y apellido del chofer: ")
    carga = input("Ingrese tipo de carga (madera, yerba o té): ").lower().strip()
    hora = input("Ingrese hora de egreso: ")

    # Normalizar y contar si es té
    if carga in ["te", "té"]:
        carga = "té"
        contador_te += 1

    # Guardar datos
    patentes.append(patente)
    choferes.append(chofer)
    tipos_carga.append(carga)
    horas.append(hora)

# Mostrar resultados
print("\n=== DATOS DE LOS 30 CAMIONES ===")
for i in range(30):
    print(f"\nCamión {i+1}:")
    print(f" Patente: {patentes[i]}")
    print(f" Chofer: {choferes[i]}")
    print(f" Carga: {tipos_carga[i]}")
    print(f" Hora de egreso: {horas[i]}")

print(f"\nCantidad de camiones que transportaron té: {contador_te}")