dni = input("Ingrese DNI del empleado: ")
categoria = int(input("Ingrese categoría (0=Maestranza, 1=Administración, 2=Gerencia): "))

if categoria == 0:
    bruto = 23600
    jubilacion = bruto * 0.11
    obra_social = bruto * 0.03
    neto = bruto - jubilacion - obra_social
    categoria_nombre = "Maestranza"

elif categoria == 1:
    bruto = 35800
    jubilacion = bruto * 0.11
    obra_social = bruto * 0.05
    neto = bruto - jubilacion - obra_social
    categoria_nombre = "Administración"

elif categoria == 2:
    bruto = 60420
    jubilacion = bruto * 0.11
    obra_social = bruto * 0.05
    club = bruto * 0.04
    neto = bruto - jubilacion - obra_social - club
    categoria_nombre = "Gerencia"

else:
    print("Categoría inválida.")
    exit()

print(f"DNI: {dni}")
print(f"Categoría: {categoria_nombre}")
print(f"Sueldo Neto: ${neto:.2f}")