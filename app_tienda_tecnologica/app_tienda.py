import modulo_tienda as mo
import os

opcion=""
#menu
while True:
    os.system("cls")
    opcion=str(input("""
    ==========================================================
    ===============Menu de tienda en tecnologia===============
    0- Data test
    1- Registrar producto
    2- Mostrar inventario completo
    3- Buscar productos por categoría
    4- Buscar productos por stock crítico 
    5- Dar de baja producto
    6- Salir
    \nElije una opcion:  """)).strip()
    
    match (opcion):
        case "0":
            os.system("cls")
            mo.cargar_data_test()
            os.system("pause")
        case "1":
            os.system("cls")
            mo.producto()
            os.system("pause")
        case "2":
            os.system("cls")
            mo.mostrar_inventario()
            os.system("pause")
        case "3":
            os.system("cls")
            mo.buscar_por_categoria()
            os.system("pause")
        case "4":
            os.system("cls")
            mo.buscar_por_stock()
            os.system("pause")
        case "5":
            os.system("cls")
            mo.eliminar_producto()
            os.system("pause")
        case "6":
            os.system("cls")
            break
        case _:
            os.system("cls")
            print("ERROR, opcion no valida")
            os.system("pause")