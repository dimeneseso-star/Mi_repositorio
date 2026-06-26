import os
import modulo_biblioteca as ma

opcion= ""

while True:
    os.system("cls")
    opcion=str(input("""
    ============Biblioteca virtual============
    0. Carga Data test
    1. Crear registro de libro
    2. Listar todos los libros
    3. Buscar libros por autor
    4. Buscar libros por rango de paginas
    5. Eliminar registro de libro
    6.Salir
    ==========================================
    \nElije una opcion:  """)).strip()
    
    match (opcion):
        case "0":
            os.system("cls")
            ma.cargar_data_test()
            os.system("pause")
        case "1":
            os.system("cls")
            ma.agregar_libro()
            os.system("pause")
        case "2":
            os.system("cls")
            ma.mostrar_lista()
            os.system("pause")
        case "3":
            os.system("cls")
            ma.buscar_libro_por_autor()
            os.system("pause")
        case "4":
            os.system("cls")
            ma.buscar_por_rango_de_paginas()
            os.system("pause")
        case "5":
            os.system("cls")
            ma.eliminar_libro()
            os.system("pause")
        case "6":
            os.system("cls")
            print("Saliendo de la app ....")
            break
        case _:
            print("Error opción NO valida!!!")
            os.system("pause")