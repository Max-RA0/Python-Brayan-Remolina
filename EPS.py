# Sistema de Control de Turnos en una EPS

turnos = []

print("SISTEMA DE CONTROL DE TURNOS EN UNA EPS")
print("Servicios: Medicina General, Exámenes de Laboratorio, Odontología")
print("Escriba 'FIN' para terminar el registro")

while True:
    nombre = input("Ingrese el nombre del paciente: ").strip()
    if nombre.upper() == "FIN":
        break
    if nombre == "":
        print("El nombre no puede estar vacío")
        continue

    servicio = input("Ingrese el servicio: ").strip().title()
    if servicio not in ["Medicina General", "Exámenes De Laboratorio", "Odontología"]:
        print("Servicio no válido")
        continue

    turnos.append({"nombre": nombre, "servicio": servicio})

print()
print("RESUMEN DE TURNOS")
print("Total de turnos:", len(turnos))

if len(turnos) > 0:
    print("Primer paciente:", turnos[0]["nombre"])
    print("Último paciente:", turnos[-1]["nombre"])

    print("Listado alfabético de pacientes:")
    nombres = sorted([t["nombre"] for t in turnos])
    for n in nombres:
        print("-", n)

    conteo = {}
    for t in turnos:
        servicio = t["servicio"]
        conteo[servicio] = conteo.get(servicio, 0) + 1

    print("Cantidad de turnos por servicio:")
    for s, c in conteo.items():
        print(s, ":", c)
