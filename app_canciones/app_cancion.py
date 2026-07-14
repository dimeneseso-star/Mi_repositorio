import os
import modulo_cancion as mc

# --------------------------------------------------
opcion = ""

# --------------------------------------------------
while True:
    os.system("cls")
    opcion = str(input("""
    ========== MENÚ PRINCIPAL ==========
    0. Cargar data test
    1. Agregar canción
    2. Buscar canción
    3. Eliminar canción
    4. Marcar como favorita
    5. Mostrar canciones
    6. Salir
    ====================================
    Elija opción:      """)).strip()

    match (opcion):
        case "0":
            os.system("cls")
            mc.cargar_data_test()
            os.system("pause")

        case "1":
            os.system("cls")
            mc.agregar_cancion()
            os.system("pause")

        case "2":
            os.system("cls")
            mc.buscar_cancion()
            os.system("pause")

        case "3":
            os.system("cls")
            mc.eliminar_cancion()
            os.system("pause")

        case "4":
            os.system("cls")
            mc.marcar_favorita()
            os.system("pause")

        case "5":
            os.system("cls")
            mc.mostrar_canciones()
            os.system("pause")

        case "6":
            os.system("cls")
            print("....saliendo de la app")
            break

        case _:
            print("Error opción NO valida!!!")
            os.system("pause")
