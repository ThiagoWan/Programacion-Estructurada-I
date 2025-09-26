categoria = int(input("Ingrese categoría (1=Repositor, 2=Cajero, 3=Supervisor): "))

if categoria == 1:  
    bruto = 32335
    jubilacion = bruto * 0.11
    obra_social = bruto * 0.03
    bono = bruto * 0.08
    neto = bruto - jubilacion - obra_social
    print(f"Sueldo Neto: ${neto:.2f}")
    print(f"Descuento Jubilación: ${jubilacion:.2f}")
    print(f"Descuento Obra Social: ${obra_social:.2f}")
    print(f"Bono en compras: ${bono:.2f}")

elif categoria == 2:  
    bruto = 38630.89
    jubilacion = bruto * 0.11
    obra_social = bruto * 0.03
    neto = bruto - jubilacion - obra_social
    print(f"Sueldo Neto: ${neto:.2f}")
    print(f"Descuento Jubilación: ${jubilacion:.2f}")
    print(f"Descuento Obra Social: ${obra_social:.2f}")

elif categoria == 3:  
    bruto = 45560.20
    jubilacion = bruto * 0.11
    obra_social = bruto * 0.03
    neto = bruto - jubilacion - obra_social
    print(f"Sueldo Neto: ${neto:.2f}")
    print(f"Descuento Jubilación: ${jubilacion:.2f}")
    print(f"Descuento Obra Social: ${obra_social:.2f}")

else:
    print("Categoría inválida.")