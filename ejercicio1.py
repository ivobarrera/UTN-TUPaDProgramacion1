#Ejercicio 1— “Caja del Kiosco”

nombre = input("Ingresa tu nombre: ")

while nombre == "" or not nombre.isalpha():
    nombre = input("Error, debes ingresar un nombre valido: ")

cantidadDeProductos = input("Ingresa la cantidad de productos a comprar: ")

while not cantidadDeProductos.isdigit() or int(cantidadDeProductos) <= 0:
    cantidadDeProductos = input("Error, ingresa una cantidad positiva: ")

cantidadDeProductos = int(cantidadDeProductos)

precioTotal = 0
descuentoTotal = 0
precioConDescuentoTotal = 0

print(f"\nCliente: {nombre}")
print(f"Cantidad de productos: {cantidadDeProductos}")

for producto in range(cantidadDeProductos):
    precio = input(f"Ingrese el precio del producto {producto + 1}: ")

    while not precio.isdigit or int(precio)<=0:
        precio = input(f"Error!. Ingrese un precio para el producto {producto + 1} que sea valido: ")

    precio = int(precio)
    precioTotal += precio

    desc = input("¿Tiene descuento?(S/N): ")

    while desc.upper() not in ["S", "N"]:
        desc = input("Error, debes ingresar S o N: ")

    print(f"\nProducto {producto+1} - Precio: {precio}  Descuento (S/N): {desc}\n")

    if desc.upper() == "S":
        descuento = precio * 0.10
        precioConDescuento = precio - descuento
        descuentoTotal += descuento 
        precioConDescuentoTotal += precioConDescuento
    else:
        precioConDescuentoTotal += precio

promedio = precioConDescuentoTotal / cantidadDeProductos

print(f"Total sin descuento: ${precioTotal}")
print(f"Total con descuento: ${precioConDescuentoTotal:.2f}")
print(f"Ahorro: ${descuentoTotal:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

print("\n------------------- Fin -------------------")


