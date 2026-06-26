import modulo_estudiante as me
import os

# variable
opcion = ""
# codigo
while True:
    os.system("cls")
    opcion = str(input("""
    ------------Menu de registro------------
    0. CARGAR DATA TEST (datos de testing)
    1. Registrar estudiante
    2. Listar estudiante
    3. Modificar estudiante
    4. Eliminar estudiante
    5. Buscar estudiante
    6. Salir
    \nElija una opcion:  """)).strip()

    match (opcion):
        case "0":
            os.system("cls")
            me.cargar_data_test()
            os.system("pause")
        case "1":
            os.system("cls")
            me.registrar_estudiante()  # llamamos a la funcion de modulo (control+clik en link)
            os.system("pause")
        case "2":
            os.system("cls")
            me.registrar_estudiante()
            os.system("pause")
        case "3":
            os.system("cls")
            me.listar_estudiantes()  # pendiente
            os.system("pause")
        case "4":
            os.system("cls")
            me.eliminar_estudiante()
            os.system("pause")
        case "5":
            os.system("cls")
            me.buscar_estudiante_run()
            os.system("pause")
        case "6":
            os.system("cls")
            break
        case _:
            print("ERROR: opcion no valida")
            os.system("pause")
