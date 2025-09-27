afirmacion = True

invetario ={"zapatos": 50, "camisetas": 100, "pantalones": 75}

def mostrar_invetatiorio():
    print("invetario actual:")
    for producto, cantidad in invetario.items():
        print(f"{producto}: {cantidad} unidades")

def vender_producto(inventario):
    producto = input ("que producto deseas:").lower()
    cantidad = int(input("cuantas unidades {producto} deseas:"))
    if producto in inventario:
        if inventario[producto] >= cantidad:
            inventario[producto] -= cantidad
            print(f"has vendido {cantidad} unidades de {producto}.")
        else:
            print(f"no hay suficientes unidades de {producto}.")
    else:
        print(f"el producto {producto} no existe en el inventario.")
def agregar_producto(inventario):
    producto = input("ingrese el nombre del producto:").lower()
    cantidad = int(input(f"ingrese la cantidad de {producto} a agregar:"))
    if producto in inventario:
        inventario[producto] += cantidad
    else:
        inventario[producto] = cantidad
    print(f"se han agregado {cantidad} unidades de {producto} al inventario.")
def valor_total(inventario):
    precio_producto_str = input("precio del producto:")
    cantidad = int (cantidad.str)
    precio_producto_str =int (precio_producto_str)
    valor_total = precio_producto_str *cantidad.str

    print ("precio")
def buscar_producto(inventario):
    producto = input("ingrese el nombre del producto a buscar:").lower()
    if producto in inventario:
        print(f"{producto}: {inventario[producto]} unidades")
    else:
        print(f"el producto {producto} no existe en el inventario.")

def menu(inventario):
    while True:

            print ("1.REGISTAR PRODUCTO")
            print ("2. MOSTAR INVENTRIO.")
            print ("3. CALCULAR VALOR T.")
            print("4. BUSCAR  PRODUCTO.")
            print("5. REGISTRAR  VENTA.")
            print("6.SALIR DEL SISTEMA.")

            print = ()

            opcion = input (' seleccione una opcion: ')
            if opcion == "1":
                agregar_producto(inventario)
            elif opcion == "2":
                mostrar_invetatiorio(inventario)
            elif opcion == "3":
                vender_producto(inventario)
            elif opcion == "4":
                buscar_producto(inventario)
            elif opcion == "5":
                vender_producto(inventario)
                break
            else: 
                    print ("opcion no valida")





