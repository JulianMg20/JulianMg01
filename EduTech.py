def registar_estudiante():
    global estudiantes
    nombre_del_estudiante = input("ingrese el nombre del estudiante: ")
    asignatura = input("Ingrese la asignatura: ")
    calificacion = int(input("Ingrese la calificación: "))
    estudiantes[nombre_del_estudiante] = asignatura, calificacion 
    print("Estudiante registrado exitosamente.")
def listar_estudiantes():
    global estudiantes
    for estudiante in estudiantes:
        print(
            """
            NOMBRE: {}
            ASIGNATURA: {}
            CALIFICACION: {}
            """.format(estudiante, estudiantes[estudiante][0], estudiantes[estudiante][1]))
        print("estudiante listado exitosamente.")
    if not estudiantes:
        print("No hay estudiantes registrados.")

def buscar_estudiantes():
    len_estudiantes = len(estudiantes)
    for i in range(len_estudiantes):
        nombre = input("Ingrese el nombre del estudiante a buscar: ")
        if nombre in estudiantes:
            print(
                """
                NOMBRE: {}
                ASIGNATURA: {}
                CALIFICACION: {}
                """.format(nombre, estudiantes[nombre][0], estudiantes[nombre][1]))
        else:
            print("Estudiante no encontrado.")
def promedio_estudiantes():
    
    if not estudiantes:
        print("No hay estudiantes registrados.")
    else:
        print()

estudiantes = {}

while True:
    print("[1]________agregar estudiante____________")
    print("[2]________listar estudiantes____________")
    print("[3]________buscar estudiantes_____________")
    print("[4]________promedio estudiantes____________")
    print("[5]________salir__________________________")
    option = int (input("Seleccione una opcion: "))
    if option == 1:
        registar_estudiante()
    elif option == 2:
        listar_estudiantes()
    elif option == 3:
        buscar_estudiantes()
    elif option == 4:
        promedio_estudiantes()
    elif option == 5:
       respuesta = input("¿Quieres salir del programa? (s/n): ").lower()
       if respuesta == "s":
        print("Saliendo del programa.")
             
    else:
           print("Regresando al menú principal.")
