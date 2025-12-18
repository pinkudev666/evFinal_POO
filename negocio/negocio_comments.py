from servicios.cliente_api import ClienteAPI
from modelos.clases import Comentario

# --- MEMORIA TEMPORAL ---
comentarios_locales = []

def listar_comentarios_negocio():
    codigo, data = ClienteAPI.get("comments")
    lista_final = []
    
    if codigo == 200:
        for item in data:
            if all(k in item for k in ("postId", "id", "name", "email", "body")):
                nuevo_comment = Comentario(
                    postId=item['postId'],
                    id=item['id'],
                    name=item['name'],   
                    email=item['email'],
                    body=item['body']
                )
                lista_final.append(nuevo_comment)
    
    if comentarios_locales:
        lista_final.extend(comentarios_locales)
            
    return codigo, lista_final

# AHORA PEDIMOS ASUNTO Y CUERPO
def crear_comentario_negocio(post_id, asunto, email_autor, cuerpo):
    if not str(post_id).isdigit():
        return 400, {"error": "El ID del Post debe ser numérico."}
    
    if not asunto or not cuerpo:
        return 400, {"error": "Asunto y Cuerpo son obligatorios."}

    payload = {
        "postId": int(post_id),
        "name": asunto,       # Mapeamos Asunto -> name
        "email": email_autor,
        "body": cuerpo
    }
    
    codigo, resp = ClienteAPI.post("comments", payload)
    
    if codigo == 201:
        nuevo_id = 501 + len(comentarios_locales)
        nuevo_obj = Comentario(
            postId=int(post_id),
            id=nuevo_id,
            name=asunto,      # Guardamos el Asunto
            email=email_autor,
            body=cuerpo
        )
        comentarios_locales.append(nuevo_obj)
        
    return codigo, resp

# AHORA PERMITIMOS EDITAR ASUNTO Y CUERPO
def actualizar_comentario_negocio(id_comment, nuevo_asunto, nuevo_cuerpo, email_original, post_id_original):
    # 1. Actualizar local
    global comentarios_locales
    for c in comentarios_locales:
        if str(c.id) == str(id_comment):
            c.name = nuevo_asunto  # Actualizamos Asunto
            c.body = nuevo_cuerpo  # Actualizamos Cuerpo
            return 200, {"msg": "Comentario local actualizado."}

    # 2. Actualizar API
    payload = {
        "name": nuevo_asunto,  # Enviamos nuevo asunto
        "body": nuevo_cuerpo,  # Enviamos nuevo cuerpo
        "email": email_original,
        "postId": post_id_original
    }
    return ClienteAPI.put(f"comments/{id_comment}", payload)

def eliminar_comentario_negocio(id_comment):
    global comentarios_locales
    inicial = len(comentarios_locales)
    comentarios_locales = [c for c in comentarios_locales if str(c.id) != str(id_comment)]
    
    if len(comentarios_locales) < inicial:
        return 200, {"msg": "Comentario local eliminado."}

    codigo_check, _ = ClienteAPI.get(f"comments/{id_comment}")
    if codigo_check == 404:
        return 404, {"error": f"El comentario ID {id_comment} no existe."}

    return ClienteAPI.delete(f"comments/{id_comment}")