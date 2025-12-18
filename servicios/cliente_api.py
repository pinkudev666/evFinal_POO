import os
import time
import requests
import urllib3  # Importante para el error 443
from dotenv import load_dotenv

load_dotenv()
# Usamos un valor por defecto por seguridad si falla el .env
BASE_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")

# --- SOLUCIÓN ERROR 443 ---
# Desactivamos las alertas de certificado SSL para evitar bloqueos de red
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class ClienteAPI:
    
    @staticmethod
    def _request_generico(method, endpoint, data=None):
        """
        Realiza la petición HTTP con sistema de REINTENTOS automáticos y BYPASS SSL.
        """
        url = f"{BASE_URL}/{endpoint}"
        max_reintentos = 3 
        
        for intento in range(max_reintentos):
            try:
                response = None
                # verify=False es la CLAVE para arreglar el error 443
                if method == 'GET':
                    response = requests.get(url, timeout=5, verify=False)
                elif method == 'POST':
                    response = requests.post(url, json=data, timeout=5, verify=False)
                elif method == 'PUT':
                    response = requests.put(url, json=data, timeout=5, verify=False)
                elif method == 'DELETE':
                    response = requests.delete(url, timeout=5, verify=False)

                # Si conecta, devolvemos resultado inmediatamente
                try:
                    return response.status_code, response.json()
                except ValueError:
                    return response.status_code, {}

            # --- GESTIÓN DE REINTENTOS ---
            except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
                print(f"\n[!] Error de conexión (Intento {intento + 1}/{max_reintentos})...")
                
                if intento < max_reintentos - 1:
                    time.sleep(1) # Espera breve
                else:
                    # Si falla la 3ra vez
                    return 503, {"error": f"Fallo tras {max_reintentos} intentos: {e}"}
            
            except Exception as e:
                return 500, {"error": f"Error inesperado: {e}"}

        return 503, {"error": "Servicio no disponible"}

    # --- MÉTODOS PÚBLICOS (Puente con Negocio) ---
    
    @staticmethod
    def get(endpoint):
        return ClienteAPI._request_generico('GET', endpoint)

    @staticmethod
    def post(endpoint, data):
        return ClienteAPI._request_generico('POST', endpoint, data)

    @staticmethod
    def put(endpoint, data):
        return ClienteAPI._request_generico('PUT', endpoint, data)

    @staticmethod
    def delete(endpoint):
        return ClienteAPI._request_generico('DELETE', endpoint)