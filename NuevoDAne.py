# datos iniciales
poblacion = {
    2018: {"Bogota": 7830, "Antioquia": 6420, "Valle del Cauca": 4840},
    2019: {"Bogota": 7900, "Antioquia": 6480, "Valle del Cauca": 4900},
    2020: {"Bogota": 7970, "Antioquia": 6535, "Valle del Cauca": 4955},
    2021: {"Bogota": 8050, "Antioquia": 6590, "Valle del Cauca": 5020},
    2022: {"Bogota": 8120, "Antioquia": 6645, "Valle del Cauca": 5090},
}

# función auxiliar: busca una clave en un diccionario ignorando mayúsculas/minúsculas
def encontrar_clave_ci(dic, clave_buscada):
    clave_buscada = clave_buscada.strip().lower()
    for k in dic.keys():
        if k.strip().lower() == clave_buscada:
            return k
    return None

# 1) registrar/actualizar población
def registro_poblacion():
    try:
        anio = int(input("Ingrese el año (ej. 2023): ").strip())
    except ValueError:
        print("Año inválido. Usa números como 2023.")
        return
    departamento = input("Ingrese el departamento/ciudad: ").strip()
    try:
        pobl = int(input("Ingrese la población (número entero): ").strip())
    except ValueError:
        print("Población inválida. Usa un número entero.")
        return

    # si el año ya existe, actualizamos la entrada del departamento; si no, la creamos
    if anio in poblacion:
        poblacion[anio][departamento] = pobl
    else:
        poblacion[anio] = {departamento: pobl}
    print(f"Registrado: {departamento} -> {pobl} en {anio}")

# 2) calcular crecimiento (función "pura")
def calculo_crecimiento(p_inicial: float, p_final: float) -> float | None:
    if p_inicial == 0:
        print("No se puede calcular crecimiento si la población inicial es 0.")
        return None
    crecimiento = ((p_final - p_inicial) / p_inicial) * 100
    print(f"El crecimiento poblacional es: {crecimiento:.2f}%")
    return crecimiento

# wrapper para pedir datos al usuario (opción del menú)
def calculo_crecimiento_input():
    try:
        p_inicial = float(input("Ingrese la población inicial: ").strip())
        p_final = float(input("Ingrese la población final: ").strip())
    except ValueError:
        print("Entrada inválida. Debes ingresar números.")
        return
    calculo_crecimiento(p_inicial, p_final)

# 3) mostrar crecimiento usando los datos guardados en 'poblacion'
def mostrar_crecimiento():
    try:
        anio_inicio = int(input("Ingrese el año inicial: ").strip())
        anio_final = int(input("Ingrese el año final: ").strip())
    except ValueError:
        print("Año inválido. Debes ingresar números enteros.")
        return

    if anio_inicio not in poblacion:
        print(f"Año {anio_inicio} no encontrado en los datos.")
        return
    if anio_final not in poblacion:
        print(f"Año {anio_final} no encontrado en los datos.")
        return

    departamento_input = input("Ingrese el departamento/ciudad: ").strip()
    clave_inicio = encontrar_clave_ci(poblacion[anio_inicio], departamento_input)
    clave_final = encontrar_clave_ci(poblacion[anio_final], departamento_input)

    if clave_inicio is None or clave_final is None:
        print(f"No se encontró '{departamento_input}' en uno o ambos años.")
        print("Ejemplo de departamentos disponibles en", anio_inicio, ":", ", ".join(poblacion[anio_inicio].keys()))
        return

    p_inicial = poblacion[anio_inicio][clave_inicio]
    p_final = poblacion[anio_final][clave_final]
    calculo_crecimiento(p_inicial, p_final)

# 4) mostrar una tabla simple con los años y departamentos
def mostrar_tablas():
    print("Años y poblaciones registradas:")

# menú principal
def menu_principal():
    afirmacion = True
    menu = """
            ______________________________
           |        MENU PRINCIPAL         | 
           ------------------------------|
           |[1] Registrar población        |
           |[2] Calculador de crecimiento |
           |[3] Mostrar crecimiento       |
           |[4] Mostrar tablas            |
           |[5] Salir                     |
           |______________________________|
    """
    while afirmacion:
        print(menu)
        try:
            opcion = int(input("Seleccione una opción (1-5): ").strip())
        except ValueError:
            print("Opción inválida. Ingresa un número entre 1 y 5.")
            continue

        print(f"Opción seleccionada: {opcion}")

        if opcion == 1:
            registro_poblacion()
        elif opcion == 2:
            calculo_crecimiento_input()
        elif opcion == 3:
            mostrar_crecimiento()
        elif opcion == 4:
            mostrar_tablas()
        elif opcion == 5:
            print("SALIENDO...")
            afirmacion = False
        else:
            print("Opción no válida. Intenta nuevamente.")

if __name__ == "__main__":
    menu_principal()

