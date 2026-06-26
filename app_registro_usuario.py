import modulo_usuario as mi
import os

opcion = ""

# Menu
while True:
    os.system("cls")
    opcion=str(input("""
    ============Biblioteca virtual============
    0. Carga Data test
    1. Ingresar usuario
    2. Buscar usuario
    3. Eliminar usuario
    4.Salir
    ==========================================
    \nElije una opcion:  """)).strip()
    
    match (opcion):
        case "0":
            os.system("cls")
            mi.cargar_data_test()
            os.system("pause")
        case "1":
            os.system("cls")
            mi.registro_usuario()
            os.system("pause")
        case "2":
            os.system("cls")
            mi.buscar_usuario()
            os.system("pause")
        case "3":
            os.system("cls")
            mi.eliminar_usuario()
            os.system("pause")
        case "4":
            os.system("cls")
            print("Saliendo de la app ....")
            break
        case _:
            print("Error opción NO valida!!!")
            os.system("pause")