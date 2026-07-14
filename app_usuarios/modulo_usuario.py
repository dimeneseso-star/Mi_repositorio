import os

# lista
usuarios_list = []


# validadores
def validar_texto_vacio(texto):
    if len(texto.strip()) == 0:
        print("ERROR, no puede quedar vacío")
        return False
    return True

# validar que no esté duplicado (para registro)
def validar_duplicado(texto):
    for usuario in usuarios_list:
        if usuario["nombre_usuario"].strip().lower() == texto.strip().lower():
            print("ERROR, este usuario ya está registrado")
            return False
    return True

def validar_sexo(sexo):
    if sexo in ["M", "F"]:
        return True
    else:
        print("ERROR, solo es valido M o F")
        return False


def validar_password(password):
    if len(password.strip()) < 8:
        print("ERROR, mínimo 8 caracteres")
        return False
    if " " in password:
        print("ERROR, no puede tener espacios")
        return False
    if not any(letra.isnumeric() for letra in password):
        print("ERROR, debe contener al menos un número")
        return False
    if not any(letra.isalpha() for letra in password):
        print("ERROR, debe contener al menos una letra")
        return False
    return True


def imprimir_usuario(usuario):
    print(f"""
    ------------------------------------------------
    Nombre usuario: {usuario["nombre_usuario"]}
    Sexo:           {usuario["sexo"]}
    Password:       {usuario["password"]}  """)


# tramsacciones
# registro — necesita ambas
def registro_usuario():
    nombre_usuario = input("Ingresa nombre: ").strip().lower()
    while not validar_texto_vacio(nombre_usuario) or not validar_duplicado(nombre_usuario):
        nombre_usuario = input("Ingresa nombre: ").strip().lower()
    # ... resto igual
    
    sexo = (input("Ingrese su sexo: ")).strip().upper()
    while not validar_sexo(sexo):
        sexo = input("Ingrese su sexo: ").strip().upper()
    
    password = (input("Ingrese contraseña: ")).strip()
    while not validar_password(password):
        password = (input("Ingrese contraseña: ")).strip()
    # cargar json
    usuario = {
        "nombre_usuario": nombre_usuario,
        "sexo": sexo,
        "password": password,
    }
    # json
    usuarios_list.append(usuario)
    print(" <<< registro almacenado >>> ")
#transaccion para buscar usuario
def buscar_usuario():
    nombre_usuario = input("Ingresa nombre a buscar: ").strip().lower()
    while not validar_texto_vacio(nombre_usuario):
        nombre_usuario = input("Ingresa nombre a buscar: ").strip().lower()
    password = (input("Ingrese contraseña: ")).strip()
    while not validar_password(password):
        password = (input("Ingrese contraseña: ")).strip()
    encontrado = False
    for usuario in usuarios_list:
        if usuario["nombre_usuario"].strip().lower() == nombre_usuario and usuario["password"].strip() == password:
            encontrado = True
            imprimir_usuario(usuario)
    if not encontrado:
        print("ERROR, usuario no encontrado")
#transaccion para eliminar usuario
def eliminar_usuario():
    nombre_usuario = input("Ingresa nombre: ").strip().lower()
    while not validar_texto_vacio(nombre_usuario):
        nombre_usuario = input("Ingresa nombre: ").strip().lower()
    encontrado=False
    for usuario in usuarios_list:
        if usuario["nombre_usuario"].strip().lower() == nombre_usuario:
            usuarios_list.remove(usuario)
            print(f"<<< Usuario {usuario['nombre_usuario']} ha sido eliminado >>>")
            encontrado = True
            break
    if not encontrado:
        print("ERROR, usuario no encontrado")
# data test
def cargar_data_test():
    usuario_1 = {"nombre_usuario": "Diego", "sexo": "M", "password": "password1"}
    usuario_2 = {"nombre_usuario": "Sandra", "sexo": "F", "password": "password2"}
    usuario_3 = {"nombre_usuario": "Marcel", "sexo": "M", "password": "password3"}
    usuarios_list.append(usuario_1)
    usuarios_list.append(usuario_2)
    usuarios_list.append(usuario_3)
    print("\n <<< data test cargada >>>")
