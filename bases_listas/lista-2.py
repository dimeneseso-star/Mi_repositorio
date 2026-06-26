# Los nombres de colecciones son en pluras
# Las listas usualmente agregan "list"
# EJ: notas, sueldos_list, nombres_list

notas_list = []  # lista vacia

while True:
    notas_list.append(float(input("Ingrese nota: ")))
    # sum (suma los elementos), len(cuenta los elementos)
    prom = sum(notas_list) / len(notas_list)
    print(f"""
        notas: {notas_list}
        promedio: {prom} """)
