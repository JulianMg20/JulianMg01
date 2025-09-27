

empleados = {}  

def registrar_datos():
    nombre = input("Ingrese el nombre del empleado: ").strip()
    proyecto = input("Ingrese el proyecto asignado: ").strip()
    
    print("Datos registrados:", nombre, "-", proyecto)

def calcular_promedio():
    try:
        a = float(input("Ingrese promedio 1: "))
        b = float(input("Ingrese promedio 2: "))
        c = float(input("Ingrese promedio 3: "))
    except ValueError:
        print("Entrada inválida. Debes ingresar números.")
        return None
    suma = a + b + c
    promedio = round(suma / 3, 2)  
    print(f"El promedio es: {promedio}")
    return promedio

def clasificar_desempeno(promedio):
    try:
        p = float(promedio)
    except (TypeError, ValueError):
        return "N/D"
    if p >= 8.5:
        return "Sobresaliente"
    elif p >= 6.5:
        return "Aceptable"
    elif p >= 5.5:
        return "Malo"
    else:
        print(0)

def mostrar_reporte():
    print("\n---- REPORTE DE EMPLEADOS ----")
    if not empleados:
        print("No hay empleados registrados.")
    else:
        
        print(f"{'Nombre':<12} | {'Proyecto':<12} | {'Promedio':<8} | {'Desempeño'}")
        print("-" * 50)
        for nombre, datos in empleados.items():
            proj = datos.get('proyecto', 'N/D')
            prom = datos.get('promedio')
            prom_str = f"{prom:.2f}" if isinstance(prom, (int, float)) else "N/D"
            des = datos.get('desempeno', 'N/D')
            print(f"{nombre:<12} | {proj:<12} | {prom_str:<8} | {des}")
    print("-------------------------------\n")


def main():
    while True:
        print("[1] REGISTRAR DATOS")
        print("[2] CALCULAR PROMEDIO (y asignarlo a un empleado)")
        print("[3] CLASIFICAR DESEMPEÑO (usando promedio existente o manual)")
        print("[4] MOSTRAR REPORTE")
        print("[5] SALIR")

        try:
            opt = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida. Intenta de nuevo.")
            continue

        if opt == 1:
            registrar_datos()

        elif opt == 2:
            nombre = input("Ingrese el nombre del empleado a asignar el promedio: ").strip()
            if nombre == "":
                print("Nombre vacío.")
                continue
            
            proyecto = input("Ingrese el proyecto asignado: ").strip()
            empleados[nombre] = {'proyecto': proyecto, 'promedio': None, 'desempeno': None}
            prom = calcular_promedio()
            if prom is not None:
                empleados[nombre]['promedio'] = prom
                empleados[nombre]['desempeno'] = clasificar_desempeno(prom)

        elif opt == 3:
            
            entrada = input("Ingresa el promedio a clasificar (o deja vacío para usar un empleado): ").strip()
            if entrada == "":
                nombre = input("Nombre del empleado: ").strip()
                if nombre in empleados and empleados[nombre]['promedio'] is not None:
                    print("Desempeño:", empleados[nombre]['desempeno'])
                else:
                    print("Empleado no existe o no tiene promedio asignado.")
            else:
                print("Desempeño:", clasificar_desempeno(entrada))

        elif opt == 4:
            mostrar_reporte()

        elif opt == 5:
            respuesta = input("¿Quieres salir del programa? (si/no): ").lower()
            if respuesta == "si":
                print("Saliendo del programa...")
                break
            else:
                print("Regresando al menú principal.")

        else:
            print("Opción no válida. Intenta nuevamente.")

if __name__ == "__main__":
    main()