import os
#lista
productos_list=[]
#validadores


#transacciones
def sku_producto(sku):
    if len(sku.strip()) != 8:
        print("ERROR, el sku debe tener 8 caracteres alfanumericos")
        return False
    # vamos a dividir el sku en 2 partes, el primero seran las letras y el segundo los n°
    parte_2 = sku[4:]  # letras
    parte_1 = sku[:4]  # numeros
    
    if not parte_1.isalpha():  # todos los caracteres deben ser letras
        print("ERROR, no tiene letras al inicio")
        return False
    if not parte_2.isdigit():  # todos los caracteres deben ser numeros
        print("ERROR, no tiene numero las final")
        return False
    # si pasa todas las reglas anteriores en patente
    return True

def validar_nombre(texto):
    if len(texto.strip()) == 0:
        print("ERROR, no puede estar vacío")
        return False
    return True

def validar_texto(texto):  # solo para categoria — solo letras
    if len(texto.strip()) == 0:
        print("ERROR, no puede estar vacío")
        return False
    if not texto.strip().replace(" ", "").isalpha():
        print("ERROR, solo se permiten letras")
        return False
    return True

def validar_precio(precio):
    try:
        precio = float(precio)
        if precio > 0:
            return True
        else:
            print("ERROR, el precio debe ser mayor a cero")
            return False
    except ValueError:
        print("ERROR, el precio debe ser un número válido")
        return False

def validar_stock(stock):
    try:
        stock = int(stock)
        if stock >= 0:
            return True
        else:
            print("ERROR, debe ser un valor mayor o igual a 0")
            return False
    except ValueError:
        print("ERROR, el stock debe ser un número válido")
        return False

def validar_oferta(en_oferta):
    if en_oferta in ["S", "N"]:
        return True
    else:
        print("ERROR, es valido S o N")  # primero mensaje luego return false
        return False


#solicitudes
def producto():
    sku = input("Ingrese skun del producto: ").strip()
    while not sku_producto(sku):
        sku = input("Ingrese skun del producto: ").strip()
    # nombre usa validar_nombre
    nombre = input("Ingrese nombre del producto: ").strip().upper()
    while not validar_nombre(nombre):
        nombre = input("Ingrese nombre del producto: ").strip().upper()
    
    categoria = input("Ingrese la categoria del producto: ").strip().lower()
    while not validar_texto(categoria):
        categoria = input("Ingrese la categoria del producto: ").strip().lower()
    
    precio = input("Ingrese precio unitario: ").strip()
    while not validar_precio(precio):
        precio = input("Ingrese precio unitario: ").strip()
    precio = float(precio)
    
    en_oferta = input("El producto se encuentra en oferta? (S/N): ").strip().upper()
    while not validar_oferta(en_oferta):
        en_oferta = input("El producto se encuentra en oferta? (S/N): ").strip().upper()
    en_oferta = True if en_oferta == "S" else False #va fuera del while not
    
    stock = input("Indique el stock del producto: ")
    while not validar_stock(stock):
        stock = input("Indique el stock del producto: ")
    stock = int(stock)

#cargar json
    registro_producto = {
        "sku" : sku,
        "nombre" : nombre,
        "categoria" : categoria,
        "precio" : precio,
        "en_oferta" : en_oferta,
        "stock": stock,
    }

#json
    productos_list.append(registro_producto)
    print(".... registro almacenado!!!")
    
# <<< transacciones especiales >>>
#Mostrar inventario completo
def mostrar_inventario():
    if len(productos_list) == 0:
        print("NO hay datos en la BD")
    else:
        for registro_producto in productos_list:
            print(f"""
                Sku:        {registro_producto["sku"]}
                Nombre:     {registro_producto["nombre"]}
                Categoria:  {registro_producto["categoria"]}
                Precio:     {registro_producto["precio"]}
                En_oferta:  {"Si" if registro_producto["en_oferta"] else "No"}
                Stock:      {registro_producto["stock"]}  """)

#Buscar productos por categoría
def buscar_por_categoria():
    categoria = input("Ingrese la categoria del producto: ").strip().lower()
    while not validar_texto(categoria):
        categoria = input("Ingrese la categoria del producto: ").strip().lower()
    
    encontrado = False
    for registro_producto in (productos_list):
        if registro_producto["categoria"]==categoria:
            encontrado=True
            print(f"""
                Sku:        {registro_producto["sku"]}
                Nombre:     {registro_producto["nombre"]}
                Categoria:  {registro_producto["categoria"]}
                Precio:     {registro_producto["precio"]}
                En_oferta:  {"Si" if registro_producto["en_oferta"] else "No"}
                Stock:      {registro_producto["stock"]}  """)
    if not encontrado:
        print("No se ha encontrado dicha categoria")
#Buscar productos por stock crítico (menor a un valor ingresado)
def buscar_por_stock():
    stock = input("Indique el stock del producto: ")
    while not validar_stock(stock):
        stock = input("Indique el stock del producto: ")
    stock = int(stock)
    encontrado = False
    for registro_producto in (productos_list):
        if registro_producto["stock"] <= stock:
            encontrado=True
            print(f"""
                Sku:        {registro_producto["sku"]}
                Nombre:     {registro_producto["nombre"]}
                Categoria:  {registro_producto["categoria"]}
                Precio:     {registro_producto["precio"]}
                En_oferta:  {"Si" if registro_producto["en_oferta"] else "No"}
                Stock:      {registro_producto["stock"]}  """)
    if not encontrado:
        print("No se ha encontrado productos con menor o igual a dicho Stock")
#Dar de baja producto (Eliminar)
def eliminar_producto():
    sku = input("Ingrese skun del producto: ").strip()
    while not sku_producto(sku):
        sku = input("Ingrese skun del producto: ").strip()
    encontrado = False
    for registro_producto in (productos_list):
        if registro_producto["sku"]==sku:
            encontrado=True
            productos_list.remove(registro_producto)
            print(" <<< Registro de producto eliminado >>>")
            break
    if not encontrado:
        print("No se ha encontrado Sku del producto")
    
#data test
def cargar_data_test():
    producto_1 = {
        "sku": "prod1020",
        "nombre": "Mouse inalambrico",
        "categoria": "Accesorio",
        "precio": 15000,
        "en_oferta": False,
        "stock": 4,
    }
    producto_2 = {
    "sku": "prod2031",
    "nombre": "Teclado mecanico",
    "categoria": "Accesorio",
    "precio": 35000,
    "en_oferta": True,
    "stock": 8,
    }
    producto_3 = {
    "sku": "prod3042",
    "nombre": "Monitor 24 pulgadas",
    "categoria": "Pantalla",
    "precio": 120000,
    "en_oferta": False,
    "stock": 2,
    }
    productos_list.append(producto_1)
    productos_list.append(producto_2)
    productos_list.append(producto_3)
    print("\n <<< data test cargada >>>")