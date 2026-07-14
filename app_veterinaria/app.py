import modulo as mi
import os
def main():
    #Diccionarios
    #Diccionario Mascotas: [Nombre, Especie (perro/gato), Edad, Alta_Medica(True/False)]
    mascotas = {
        "M101":["Thor", "Perro", 5, True],
        "M102":["Luna", "Gato", 2, True],
        "M103":["Simba", "Leon", 1, False],
        "M104":["Zeus", "Perro", 8, True]
    }
    #Diccionario Clinico: [Dias_internado, Costo_tratamiento]
    clinico = {
        "M101":[3, 45000],
        "M102":[0, 15000],
        "M103":[15, 350000],
        "M104":[5, 95000]
    }
    while True:
        os.system("cls")
        opcion=input("""
        ============== VETERINARIA PLANET =================
        1. Costo total por especie
        2. Buscar mascotas por rango de edad
        3. Actualizar costo de tratamiento
        4. Registrar ingreso de mascota
        5. Salir
        ===================================================
        \nElije una opcion:  """).strip()
        match (opcion):
            case "1":
                os.system("cls")
                pass
                os.system("pause")
            case "2":
                os.system("cls")
                pass
                os.system("pause")
            case "3":
                os.system("cls")
                pass
                os.system("pause")
            case "4":
                os.system("cls")
                pass
                os.system("pause")
            case "5":
                os.system("cls")
                print("Saliendo del menu ....")
                break
            case _:
                os.system("cls")
                print("[ERROR]: ¡Opcion seleccionada no valida!")
                os.system("pause")