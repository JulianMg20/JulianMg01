def agregar_candidato():
    global candidato
    nombre = input('ingrese su nombre y apellido:')
    cargo = input('ingrese el cargo al que aspira:')
    cedula = int(input('ingrese su cedula:'))
    perfil = input('ingrese su perfil laboral:')
    candidato[nombre] = cargo, cedula, perfil
    print(candidato)

def delete(nombre):
    global candidato
    del (candidato[nombre])
    print("candidato eliminado")

def lista ():
    global  candidato
    for use in candidato:
        print(
    """
        NOMBRE {}
        CARGO {}
        CEDULA {}
        PERFIL {}
    """.format(use, candidato[use][0],candidato[use][1],candidato[use][2])
        )


candidato ={}
while True:
        print("______-Aplicacion de candidato- ______\n")
        print("[1]________agregar candidato____________")
        print("[2]________elminar candidato____________")
        print("[3]________listar candidatos___________")
        print("[4]________salir_______________________")

        option = int(input("ingrese una opcion:"))
        if option == 1:
            agregar_candidato()
        elif option == 2:
            nombre = input ("ingresa el nombre que deseas elminar:")
            delete(nombre)
        elif option == 3:
                    lista()
        elif option == 4:
                print("Saliendo del sistema... ")
                exit(0)
                
        else:
                print("opcion no valida")