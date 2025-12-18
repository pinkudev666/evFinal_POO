import os
import sys
import getpass
from dotenv import load_dotenv

from auxiliares.seguridad import encriptar_pass, validar_pass
from interfaces_usuario.menus import menu_gestion_posts, menu_gestion_usuarios, menu_gestion_comentarios

# --- 1. VALIDACIÓN DE ARRANQUE ---
load_dotenv()
if not os.getenv("API_URL"):
    print("\n[!] ADVERTENCIA: No se detectó la variable API_URL en .env")
    print("    El sistema intentará usar la URL por defecto en el código.")

# --- 2. MEMORIA DE LOGIN ---
usuarios_login = [] 

def limpiar_pantalla():
    # Detecta sistema operativo para limpiar consola
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_logo():
    print("\n" + "═"*50)
    print("   SISTEMA DE GESTIÓN API MANAGER (EV3)")
    print("═"*50)

def menu_inicio(sesion_iniciada):
    """Muestra opciones según si estás logueado o no"""
    if not sesion_iniciada:
        print("\n--- BIENVENIDO ---")
        print("1. Registrarse (Crear cuenta local)")
        print("2. Iniciar Sesión")
        print("3. Salir")
    else:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Gestión de POSTS (Noticias)")
        print("2. Gestión de USUARIOS (API)")
        print("3. Gestión de COMENTARIOS")
        print("4. Cerrar Sesión")
        print("5. Salir del Programa")
    
    return input("\n>> Seleccione una opción: ")

def main():
    sesion_activa = False
    usuario_actual = None

    while True:
        try:
            # 1. Limpiamos pantalla antes de mostrar el menú principal
            limpiar_pantalla()
            mostrar_logo()
            
            if sesion_activa:
                print(f"👤 Usuario: {usuario_actual}")

            opcion = menu_inicio(sesion_activa)

            # ------------------------------------------------
            # FLUJO SIN SESIÓN (LOGIN / REGISTRO)
            # ------------------------------------------------
            if not sesion_activa:
                if opcion == '1':
                    print("\n--- NUEVO REGISTRO ---")
                    u = input("Ingrese usuario deseado: ")
                    p = getpass.getpass("Ingrese contraseña: ")
                    
                    if u and p:
                        usuarios_login.append({"user": u, "pass": encriptar_pass(p)})
                        print("\n Usuario registrado correctamente.")
                        print("   Ahora puede iniciar sesión en la opción 2.")
                    else:
                        print("\n Error: Usuario o contraseña vacíos.")
                    
                    input("\nPresione ENTER para continuar...") # PAUSA NECESARIA

                elif opcion == '2':
                    print("\n--- INICIAR SESIÓN ---")
                    if not usuarios_login:
                        print("\n No hay usuarios registrados localmente.")
                        print("   Por favor seleccione la opción 1 primero.")
                        input("\nPresione ENTER para continuar...")
                        continue

                    u = input("Usuario: ")
                    p = getpass.getpass("Contraseña: ")
                    
                    encontrado = False
                    for user in usuarios_login:
                        if user['user'] == u and validar_pass(p, user['pass']):
                            sesion_activa = True
                            usuario_actual = u
                            encontrado = True
                            print(f"\n ¡Bienvenido al sistema, {u}!")
                            break
                    
                    if not encontrado:
                        print("\n Credenciales incorrectas.")
                    
                    input("\nPresione ENTER para continuar...") # PAUSA NECESARIA

                elif opcion == '3':
                    print("\nSaliendo... ¡Hasta luego!")
                    break
                else:
                    print("\nOpción no válida.")
                    input("Presione ENTER...")

            # ------------------------------------------------
            # FLUJO CON SESIÓN INICIADA
            # ------------------------------------------------
            else:
                if opcion == '1':
                    menu_gestion_posts()
                
                elif opcion == '2':
                    menu_gestion_usuarios()
                
                elif opcion == '3':
                    menu_gestion_comentarios()
                
                elif opcion == '4':
                    sesion_activa = False
                    usuario_actual = None
                    print("\n Sesión cerrada.")
                    input("Presione ENTER para continuar...")
                
                elif opcion == '5':
                    print("\nCerrando sistema... ¡Adiós!")
                    break
                
                else:
                    print("\nOpción no válida.")
                    input("Presione ENTER...")

        except KeyboardInterrupt:
            print("\n\nSaliendo forzosamente...")
            break
        except Exception as e:
            print(f"\n Error inesperado en el menú principal: {e}")
            input("Presione ENTER para reiniciar...")

if __name__ == "__main__":
    main()