mascotas = []

def seleccionar_mascotas ():
    especie = input("Elige una especie de mascota (perro, gato, conejo, otro): ")
    nombre = input("Escoge el nombre de tu mascota (max, coco, luna, paco): ")
    energia = input("Su energia esta en: (alta, media, baja): ")
    amigable = input ("¿Es amigable con ninos? (si / no)")
    if  amigable == "si":
            print ("Es amigable")
    else:
            print ("no es amigable")
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "energia": energia,
        "amigable_con_ninos": amigable
    }

    mascotas.append(mascota) 
    print()

def preferencias_de_usuarios ():
    especie_mascotas = input(" Mascota que vas adoptar: ")
    rango_de_edad = int (input ("Que edad busca la mascota:"))
    if rango_de_edad <=1:
        print ("edad minima")
    elif rango_de_edad >=5:
        print ("edad minima")
    else:
        print ("prefieres una mascota de edad media")

def lista_mascotas ():
    if not mascotas:
        print("No hay mascotas adoptar.")
        return

    for mascota in mascotas:
        print(
            f"""
            NOMBRE:  {mascota['nombre']}
            ESPECIE: {mascota['especie']}
            ENERGIA: {mascota['energia']}
            AMIGABLE {mascota['amigable_con_ninos']}
            """
        )
        print("Mascota compatible.")

while True:
    print("[1]    SELECCIONAR MASCOTA.     ")
    print("[2]    PREFERENCIAS DE USUARIO. ")        
    print("[3]    LISTAR MASCOTA.          ")
    print("[4]    SALIR.                   ")

    opt = int(input ("seleccione un opcion:"))
    if opt == 1:
        seleccionar_mascotas()
    
    if opt == 2:
        preferencias_de_usuarios ()
        adoptar = input ("¿Quieres adoptarla? (si / no):")
        if adoptar == "si":
                print ("adoptado")
        else: 
                print ("no adoptado")
    if opt == 3:
        lista_mascotas() 
    
    elif opt == 4:
            respuesta = input("¿Quieres salir del programa? (si/no): ").lower()
            if respuesta == "si":
                    print("Saliendo del programa...")
            else:
                print ("intenta de nuevo:")
    else:
           print("Regresando al menu principal.")



