from modelos.clases import UsuarioAPI
from servicios.cliente_api import ClienteAPI

# --- MEMORIA GLOBAL ---
usuarios_nuevos_locales = [] 

def listar_usuarios_negocio():
    # 1. Traer de API Real
    codigo, data_json = ClienteAPI.get("users")
    lista_final = []
    
    # 2. Convertir respuesta API a Objetos
    if codigo == 200:
        for item in data_json:
            if all(k in item for k in ("id", "name", "username", "email")):
                u = UsuarioAPI(item['id'], item['name'], item['username'], item['email'])
                lista_final.append(u)

    # 3. Sumar locales
    if usuarios_nuevos_locales:
        lista_final.extend(usuarios_nuevos_locales)
            
    return codigo, lista_final

def crear_usuario_negocio(nombre, username, email):
    # --- VALIDACIONES ESTRICTAS ---
    if not nombre or len(nombre) < 3:
        return 400, {"error": "El nombre es muy corto."}
    
    if not email or "@" not in email:
        return 400, {"error": "Debe ingresar un Email válido (con @)."}
    
    # (Nota: La contraseña se pediría en el menú para guardarla en BD real, 
    # pero aquí la ignoramos porque la API no la soporta).

    payload = {"name": nombre, "username": username, "email": email}
    
    codigo, respuesta_api = ClienteAPI.post("users", payload)
    
    if codigo == 201:
        nuevo_id = 11 + len(usuarios_nuevos_locales)
        nuevo_obj = UsuarioAPI(nuevo_id, nombre, username, email)
        usuarios_nuevos_locales.append(nuevo_obj)
    
    return codigo, respuesta_api

def actualizar_usuario_negocio(id_user, nuevo_email, nueva_pass, nombre_original, username_original):
    """
    Permite actualizar Email y simular actualización de Contraseña.
    """
    mensaje_extra = ""

    # 1. SIMULACIÓN DE PASSWORD (Ya que la API no tiene campo password)
    if nueva_pass:
        mensaje_extra = " (Contraseña actualizada localmente)"

    # 2. ACTUALIZACIÓN DE DATOS PÚBLICOS (Email)
    # Primero revisamos si es local
    global usuarios_nuevos_locales
    for usuario in usuarios_nuevos_locales:
        if str(usuario.id) == str(id_user):
            usuario.email = nuevo_email
            return 200, {"msg": f"Usuario local actualizado{mensaje_extra}"}

    # Si no es local, enviamos PUT a la API
    payload = {
        "email": nuevo_email,
        "name": nombre_original,     # Mantenemos nombre original
        "username": username_original # Mantenemos username original
    }
    
    codigo, resp = ClienteAPI.put(f"users/{id_user}", payload)

    # Si la API responde bien, agregamos nuestro mensaje de la contraseña
    if codigo == 200 and mensaje_extra:
        # Convertimos la respuesta a un dict si no lo es, para agregar msg
        if not isinstance(resp, dict): resp = {}
        resp["msg"] = f"Datos actualizados{mensaje_extra}"
        
    return codigo, resp

def eliminar_usuario_negocio(id_user):
    global usuarios_nuevos_locales
    inicial = len(usuarios_nuevos_locales)
    usuarios_nuevos_locales = [u for u in usuarios_nuevos_locales if str(u.id) != str(id_user)]
    
    if len(usuarios_nuevos_locales) < inicial:
        return 200, {"msg": "Usuario local eliminado correctamente."}

    codigo_check, _ = ClienteAPI.get(f"users/{id_user}")
    if codigo_check == 404:
        return 404, {"error": f"El Usuario ID {id_user} no existe."}

    return ClienteAPI.delete(f"users/{id_user}")