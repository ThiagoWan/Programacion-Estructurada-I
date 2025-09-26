for cliente in range(1, 6):
    dni = input(f"Ingrese DNI del cliente {cliente}: ")
    servicio = int(input("Ingrese tipo de servicio (1=30MB, 2=50MB, 3=100MB): "))

    if servicio == 1:
        monto = 750
    elif servicio == 2:
        monto = 1100
    elif servicio == 3:
        monto = 1500 * 0.95  # 5% de descuento
    else:
        print("Servicio inválido.")
        continue

    print(f"Cliente {cliente} | DNI: {dni} | Servicio: {servicio} | Monto a pagar: ${monto:.2f}\n")