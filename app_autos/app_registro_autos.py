import os
import modulo_registro_autos as ma

# variable
opcion = ""
# codigo principal
while True:
    os.system("cls")
    opcion = str(input("""
    ---------Menu de registro de automoviles--------
    0. CARGAR DATA TEST (datos de testing)
    1. Crear registro de auto
    2. Listar todos los autos
    3. Buscar por marca
    4. Buscar por rango de precio
    5. Eliminar registro auto
    6.Salir
    \nElije una opcion: """)).strip()

    match (opcion):
        case "0":
            os.system("cls")
            ma.cargar_data_test()
            os.system("pause")
        case "1":
            os.system("cls")
            ma.agregar_auto()  # transaccion
            os.system("pause")
        case "2":
            os.system("cls")
            ma.listar_autos()
            os.system("pause")
        case "3":
            os.system("cls")
            ma.buscar_marca()
            os.system("pause")
        case "4":
            os.system("cls")
            ma.buscar_rango_precio()
            os.system("pause")
        case "5":
            os.system("cls")
            ma.eliminar_registro_auto()
            os.system("pause")
        case "6":
            os.system("cls")
            break
        case _:
            os.system("cls")
            print("ERROR, opcion no valida")
            os.system("pause")
