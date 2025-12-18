import os
import getpass
from prettytable import PrettyTable
# Importamos la lógica de negocio que acabamos de crear
from negocio.negocio_posts import listar_posts_negocio, crear_post_negocio, actualizar_post_negocio, eliminar_post_negocio
from negocio.negocio_users import listar_usuarios_negocio, crear_usuario_negocio, actualizar_usuario_negocio, eliminar_usuario_negocio
from negocio.negocio_comments import listar_comentarios_negocio, crear_comentario_negocio, actualizar_comentario_negocio, eliminar_comentario_negocio


def limpiar_pantalla():
    # Detecta sistema operativo para limpiar consola
    os.system('cls' if os.name == 'nt' else 'clear')

def imprimir_respuesta(codigo, data=None):
    """Muestra mensajes claros según el código HTTP devuelto."""
    print("\n" + "-"*40)
    
    if 200 <= codigo < 300:
        print(f" [ÉXITO] Operación realizada (Código {codigo})")
        if data and isinstance(data, dict) and "msg" in data:
            print(f">> Mensaje: {data['msg']}")
        elif data and isinstance(data, dict) and "id" in data:
            print(f">> ID del objeto: {data['id']}")
            
    elif codigo == 404:
        print(f" [ERROR 404] No encontrado.")
        if data: print(f">> Detalle: {data}")
        
    elif codigo == 503:
        print(f" [ERROR 503] Problema de conexión.")
        if data: print(f">> Detalle: {data}")
        
    else:
        print(f"[ESTADO {codigo}] Respuesta del sistema.")
        if data: print(f">> {data}")
        
    print("-" * 40)
    input("Presione ENTER para continuar...")

def mostrar_tabla_posts(lista_posts):
    if not lista_posts:
        print(">> No hay posts para mostrar.")
        return

    tabla = PrettyTable()
    tabla.field_names = ["ID", "User", "Título", "Resumen"]
    tabla.align = "l"

    for p in lista_posts:
        # Recortamos textos largos para que quepan en pantalla
        resumen_body = (p.body[:40] + '...') if len(p.body) > 40 else p.body
        resumen_title = (p.title[:25] + '...') if len(p.title) > 25 else p.title
        tabla.add_row([p.id, p.userId, resumen_title, resumen_body])
    
    print(tabla)

def mostrar_tabla_usuarios(lista_users):
    if not lista_users:
        print(">> No hay usuarios.")
        return

    tabla = PrettyTable()
    tabla.field_names = ["ID", "Nombre", "Username", "Email"]
    tabla.align = "l"
    
    for u in lista_users:
        tabla.add_row([u.id, u.name, u.username, u.email])
    
    print(tabla)

def mostrar_tabla_comentarios(lista_comms):
    if not lista_comms:
        print(">> No hay comentarios.")
        return

    tabla = PrettyTable()
    # Ahora las columnas reflejan la realidad de la API
    tabla.field_names = ["ID", "PostID", "Autor (Email)", "Asunto", "Resumen"]
    tabla.align = "l"
    
    for c in lista_comms:
        resumen_body = (c.body[:30] + '...') if len(c.body) > 30 else c.body
        resumen_asunto = (c.name[:20] + '...') if len(c.name) > 20 else c.name
        
        tabla.add_row([c.id, c.postId, c.email, resumen_asunto, resumen_body])
    
    print(tabla)

# ==========================================
# 2. MENÚS DE GESTIÓN
# ==========================================

def menu_gestion_posts():
    while True:
        limpiar_pantalla()
        print("\n--- GESTIÓN DE POSTS ---")
        print("1. Listar Posts")
        print("2. Crear Post")
        print("3. Editar Post")
        print("4. Eliminar Post")
        print("5. Volver al Menú Principal")
        
        opc = input("\nSeleccione: ")
        
        if opc == '1':
            print("\nCargando posts...")
            codigo, lista = listar_posts_negocio()
            if codigo == 200:
                mostrar_tabla_posts(lista)
            else:
                imprimir_respuesta(codigo, lista)
            input("\nEnter para continuar...")

        elif opc == '2':
            print("\n--- NUEVO POST ---")
            t = input("Título: ")
            c = input("Contenido: ")
            codigo, resp = crear_post_negocio(t, c)
            imprimir_respuesta(codigo, resp)

        elif opc == '3':
            id_p = input("ID del Post a editar: ")
            
            # Smart Edit: Buscamos el post para mostrar los datos actuales
            print("Buscando datos actuales...")
            codigo_get, lista = listar_posts_negocio()
            post_actual = next((p for p in lista if str(p.id) == str(id_p)), None)
            
            if post_actual:
                print(f"\nEditando: {post_actual.title}")
                print("(Deje vacío para mantener el valor actual)")
                
                nuevo_t = input(f"Título [{post_actual.title[:15]}...]: ") or post_actual.title
                nuevo_c = input(f"Cuerpo [{post_actual.body[:15]}...]: ") or post_actual.body
                
                # Necesitamos pasar el userId original para no romper el objeto
                codigo, resp = actualizar_post_negocio(id_p, nuevo_t, nuevo_c, post_actual.userId)
                imprimir_respuesta(codigo, resp)
            else:
                print(">> Post no encontrado.")
                input("Enter para continuar...")

        elif opc == '4':
            id_p = input("ID Post a eliminar: ")
            codigo, resp = eliminar_post_negocio(id_p)
            imprimir_respuesta(codigo, resp)

        elif opc == '5':
            break
def menu_gestion_usuarios():
    while True:
        limpiar_pantalla()
        print("\n--- GESTIÓN DE USUARIOS ---")
        print("1. Listar Usuarios")
        print("2. Crear Nuevo Usuario")
        print("3. Editar Usuario (Email y Contraseña)")
        print("4. Eliminar Usuario")
        print("5. Volver")
        
        opc = input("\nSeleccione: ")

        if opc == '1':
            print("\nCargando usuarios...")
            codigo, lista = listar_usuarios_negocio()
            if codigo == 200:
                mostrar_tabla_usuarios(lista)
            else:
                imprimir_respuesta(codigo, lista)
            input("\nEnter para continuar...")

        elif opc == '2':
            print("\n--- NUEVO USUARIO ---")
            n = input("Nombre Real: ")
            u = input("Username (Apodo): ")
            
            # --- ARREGLO 1: Email Obligatorio ---
            while True:
                e = input("Email (Obligatorio): ")
                if e and "@" in e:
                    break
                print(">> Error: El email es requerido y debe tener '@'.")

            # --- ARREGLO 2: Contraseña Oculta ---
            # Usamos getpass para que no se vean los caracteres
            p = getpass.getpass("Contraseña Inicial: ")
            
            codigo, resp = crear_usuario_negocio(n, u, e)
            imprimir_respuesta(codigo, resp)

        elif opc == '3':
            id_u = input("ID Usuario a editar: ")
            
            print("Buscando datos actuales...")
            codigo_get, lista = listar_usuarios_negocio()
            user_actual = next((u for u in lista if str(u.id) == str(id_u)), None)
            
            if user_actual:
                print(f"\n>> Editando a: {user_actual.name} ({user_actual.username})")
                print("(Deje vacío y presione Enter para mantener el valor actual)")
                
                # 1. Editar Email
                nuevo_email = input(f"Email [{user_actual.email}]: ") or user_actual.email
                
                # --- ARREGLO 3: Editar Contraseña (Oculta) ---
                print("--- Cambio de Contraseña ---")
                nueva_pass = getpass.getpass("Nueva Contraseña (Enter para no cambiar): ")
                
                # Enviamos todo a negocio (el password irá vacío si dio enter)
                codigo, resp = actualizar_usuario_negocio(
                    id_u, 
                    nuevo_email, 
                    nueva_pass, 
                    user_actual.name, 
                    user_actual.username
                )
                imprimir_respuesta(codigo, resp)
            else:
                print(">> Usuario no encontrado.")
                input("Enter para continuar...")

        elif opc == '4':
            id_u = input("ID Usuario a eliminar: ")
            codigo, resp = eliminar_usuario_negocio(id_u)
            imprimir_respuesta(codigo, resp)
            
        elif opc == '5':
            break

def menu_gestion_comentarios():
    while True:
        limpiar_pantalla()
        print("\n--- GESTIÓN DE COMENTARIOS ---")
        print("1. Listar Comentarios")
        print("2. Publicar Comentario en Post")
        print("3. Editar Comentario (Asunto y Cuerpo)")
        print("4. Eliminar Comentario")
        print("5. Volver")
        
        opc = input("\nSeleccione: ")

        if opc == '1':
            print("\nCargando comentarios...")
            codigo, lista = listar_comentarios_negocio()
            if codigo == 200:
                mostrar_tabla_comentarios(lista)
            else:
                imprimir_respuesta(codigo, lista)
            input("\nEnter para continuar...")

        # --- CREAR: Pide Asunto y Cuerpo (Email automático) ---
        elif opc == '2':
            print("\n--- NUEVO COMENTARIO ---")
            pid = input("ID del Post a comentar: ")
            
            # Ahora pedimos ASUNTO (que la API guarda en 'name')
            asunto = input("Asunto/Título: ")
            cuerpo = input("Mensaje: ")
            
            # Email automático para no molestar al usuario
            email_auto = "usuario_actual@sistema.com"
            
            codigo, resp = crear_comentario_negocio(pid, asunto, email_auto, cuerpo)
            imprimir_respuesta(codigo, resp)

        # --- EDITAR: Permite cambiar Asunto y Cuerpo ---
        elif opc == '3':
            id_c = input("ID Comentario a editar: ")
            
            print("Buscando original...")
            codigo_get, lista = listar_comentarios_negocio()
            comm_actual = next((c for c in lista if str(c.id) == str(id_c)), None)
            
            if comm_actual:
                print(f"\n>> Autor: {comm_actual.email}")
                print("(Deje vacío para mantener el valor actual)")
                
                # Smart Edit de Asunto y Cuerpo
                nuevo_asunto = input(f"Asunto [{comm_actual.name[:15]}...]: ") or comm_actual.name
                nuevo_cuerpo = input(f"Cuerpo [{comm_actual.body[:15]}...]: ") or comm_actual.body
                
                codigo, resp = actualizar_comentario_negocio(
                    id_c, 
                    nuevo_asunto, 
                    nuevo_cuerpo, 
                    comm_actual.email,  # Respetamos el email original
                    comm_actual.postId  # Respetamos el postID original
                )
                imprimir_respuesta(codigo, resp)
            else:
                print(">> Comentario no encontrado.")
                input("Enter para continuar...")

        elif opc == '4':
            id_c = input("ID Comentario a eliminar: ")
            codigo, resp = eliminar_comentario_negocio(id_c)
            imprimir_respuesta(codigo, resp)
            
        elif opc == '5':
            break