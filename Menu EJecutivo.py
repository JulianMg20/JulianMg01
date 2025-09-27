#EJECUTIVO
 
afirmacion = True
menu = """  
            ______________________
           |                      |
           |    MENU DE OPCION    | 
           |______________________|
            
            1.REGISTAR PRODUCTO.
            2. MOSTAR INVENTRIO.
            3. CALCULAR VALOR T.
            4. BUSCAR  PRODUCTO.
            5. REGISTRAR  VENTA.
            6.SALIR DEL SISTEMA.

"""
while afirmacion:
    print(menu)
    opt = int(input("BIENVENIDO A NUESTRO MENU"))
    print("seleccion de opcion:")


    if opt == 1:
        registrar = {}
    
        nombre_producto = input("Ingrese el nombre del producto: ")
        registrar[nombre_producto] = {"resgistar"}
        print (f"Producto '{nombre_producto}' registrado.")
        
    
    elif opt == 2:
        print("MOSTRAR INVENTARIO")
        
        cantidad = {}

        cantidad_incial = input("Ingrese la cantidad inicial del producto: ")
        cantidad["cantidad inicial"] = cantidad_incial
        print(f"Cantidad inicial del producto: {cantidad_incial}")

    elif opt == 3:
        print("CALCULAR VALOR TOTAL")
        
        precio_producto_str = input("ingrese el precio del producto:")
                
        precio_producto = int(precio_producto_str)
        cantidad_incial = int(cantidad_incial)
        valor_total = precio_producto * cantidad_incial

        print(f"el valor total total es : {valor_total}")

elif opt == 4:
        print("BUSCAR PRODUCTO")
        
        
            
            