from servicios.cliente_api import ClienteAPI
from modelos.clases import Post

# --- MEMORIA TEMPORAL ---
posts_locales = []

def listar_posts_negocio():
    # 1. Traer de la API
    codigo, data = ClienteAPI.get("posts")
    
    lista_final = []
    
    if codigo == 200:
        for item in data:
            # Tu constructor: (userId, id, title, body)
            nuevo_post = Post(
                item.get('userId'), 
                item.get('id'), 
                item.get('title'), 
                item.get('body')
            )
            lista_final.append(nuevo_post)
    
    # 2. Agregar los locales (Truco para la demo)
    if posts_locales:
        lista_final.extend(posts_locales)
        
    return codigo, lista_final

def crear_post_negocio(titulo, cuerpo):
    # UserId fijo en 1 para la demo
    payload = {"title": titulo, "body": cuerpo, "userId": 1}
    
    codigo, resp = ClienteAPI.post("posts", payload)
    
    if codigo == 201:
        # Generamos ID falso para que se vea en la lista (101 para arriba)
        nuevo_id = 101 + len(posts_locales)
        nuevo_obj = Post(1, nuevo_id, titulo, cuerpo)
        posts_locales.append(nuevo_obj)
        
    return codigo, resp

def actualizar_post_negocio(id_post, titulo, cuerpo, user_id):
    # Primero miramos si es uno de los nuestros (locales)
    global posts_locales
    for p in posts_locales:
        if str(p.id) == str(id_post):
            p.title = titulo
            p.body = cuerpo
            return 200, {"msg": "Post local actualizado"}

    # Si no, mandamos a la API
    payload = {"id": id_post, "title": titulo, "body": cuerpo, "userId": user_id}
    return ClienteAPI.put(f"posts/{id_post}", payload)

def eliminar_post_negocio(id_post):
    # 1. Intentamos borrar de la memoria local primero
    global posts_locales
    inicial = len(posts_locales)
    # Filtrar para dejar solo los que NO coinciden con el ID (borrar el que sí)
    posts_locales = [p for p in posts_locales if str(p.id) != str(id_post)]
    
    # Si la lista se achicó, es que borramos uno local
    if len(posts_locales) < inicial:
        return 200, {"msg": "Post local eliminado correctamente."}

    # 2. VERIFICACIÓN PREVIA 
    # Consultamos a la API si el post existe antes de intentar borrarlo
    codigo_check, _ = ClienteAPI.get(f"posts/{id_post}")

    if codigo_check == 404:
        # Si la API dice que no existe, devolvemos error 404 real
        return 404, {"error": f"El Post ID {id_post} no existe, no se puede eliminar."}

    # 3. Si existe (código 200), procedemos a enviar la orden de borrado
    return ClienteAPI.delete(f"posts/{id_post}")