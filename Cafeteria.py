# Sistema de Gestión de Pedidos en una Cafetería

menu = {
    "papitas": 3500,
    "helado": 1500,
    "agua": 2300,
    "empanada": 3400
}

pedidos = {}

def registrar_pedido():
    numero = input("Número de pedido: ")
    if numero in pedidos:
        print("El número de pedido ya existe")
        return

    nombre = input("Nombre del cliente: ").strip()
    if nombre == "":
        print("El nombre no puede estar vacío")
        return

    items = {}
    total = 0

    print("Menú disponible:")
    for producto, precio in menu.items():
        print(producto, "=", precio)

    while True:
        item = input("Ingrese producto (o 'FIN' para terminar): ").lower()
        if item == "fin":
            break
        if item not in menu:
            print("Producto no válido")
            continue
        cantidad = int(input("Cantidad: "))
        items[item] = items.get(item, 0) + cantidad
        total += menu[item] * cantidad

    if len(items) == 0:
        print("Debe seleccionar al menos un producto")
        return

    pedidos[numero] = {"cliente": nombre, "items": items, "total": total}
    print("Pedido registrado correctamente")

def consultar_pedido():
    numero = input("Número de pedido: ")
    if numero not in pedidos:
        print("Pedido no encontrado")
        return
    pedido = pedidos[numero]
    print("Cliente:", pedido["cliente"])
    print("Productos:")
    for p, c in pedido["items"].items():
        print(p, "x", c)
    print("Total:", pedido["total"])

def cancelar_pedido():
    numero = input("Número de pedido a cancelar: ")
    if numero in pedidos:
        del pedidos[numero]
        print("Pedido cancelado correctamente")
    else:
        print("Pedido no encontrado")

def ver_pedidos():
    if len(pedidos) == 0:
        print("No hay pedidos registrados")
        return
    for n, p in pedidos.items():
        print("Pedido", n, "-", p["cliente"], "-", p["total"])

def generar_reporte():
    if len(pedidos) == 0:
        print("No hay pedidos registrados")
        return
    total_pedidos = len(pedidos)
    total_recaudado = sum(p["total"] for p in pedidos.values())
    promedio = total_recaudado / total_pedidos
    mayor = max(pedidos.items(), key=lambda x: x[1]["total"])

    print("REPORTE DEL DÍA")
    print("Total pedidos:", total_pedidos)
    print("Total recaudado:", total_recaudado)
    print("Promedio por pedido:", promedio)
    print("Pedido con mayor valor:", mayor[0], "-", mayor[1]["total"])

while True:
    print()
    print("1. Registrar pedido")
    print("2. Consultar pedido")
    print("3. Cancelar pedido")
    print("4. Ver todos los pedidos")
    print("5. Generar reporte")
    print("6. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_pedido()
    elif opcion == "2":
        consultar_pedido()
    elif opcion == "3":
        cancelar_pedido()
    elif opcion == "4":
        ver_pedidos()
    elif opcion == "5":
        generar_reporte()
    elif opcion == "6":
        print("Fin del programa")
        break
    else:
        print("Opción no válida")
