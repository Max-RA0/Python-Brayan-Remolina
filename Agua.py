# Sistema de Seguimiento de Consumo de Agua en el Hogar

consumos = []
dia = 1

print("Registro de consumo diario de agua")
print("Ingrese -1 para finalizar")

while True:
    try:
        litros = float(input(f"Ingrese consumo del día {dia} (en litros): "))
        if litros == -1:
            break
        if litros <= 0:
            print("El valor debe ser mayor que cero")
            continue
        consumos.append(litros)
        dia += 1
    except ValueError:
        print("Debe ingresar un valor numérico")

if len(consumos) == 0:
    print("No se registraron consumos")
else:
    total = sum(consumos)
    promedio = total / len(consumos)
    mayor = max(consumos)
    menor = min(consumos)
    dia_mayor = consumos.index(mayor) + 1
    dia_menor = consumos.index(menor) + 1

    print()
    print("INFORME DE CONSUMO")
    print("Días registrados:", len(consumos))
    print("Consumo total:", total)
    print("Promedio de consumo:", promedio)
    print("Día con mayor consumo:", dia_mayor, "con", mayor, "litros")
    print("Día con menor consumo:", dia_menor, "con", menor, "litros")

    print("Listado de consumos en orden ascendente:")
    for c in sorted(consumos):
        print(c)
