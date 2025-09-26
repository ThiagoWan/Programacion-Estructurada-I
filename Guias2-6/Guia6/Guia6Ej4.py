def es_bisiesto(año):
    if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
        return f"{año} es bisiesto"
    else:
        return f"{año} no es bisiesto"


años = []

for i in range(1, 2):  
    a = int(input("Ingrese un año: "))
    años.append(a)

resultado = es_bisiesto(años[0])

print(resultado)