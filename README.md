# Sistema de Gestión API Manager (Evaluación 3)

Este proyecto es una aplicación de consola (CLI) robusta desarrollada en Python que permite gestionar Recursos (Posts, Usuarios y Comentarios) consumiendo una API externa (JSONPlaceholder).

El sistema implementa una arquitectura en capas (**Modelos, Negocio, Servicios e Interfaces**), gestión de seguridad local y persistencia temporal en memoria para simular operaciones CRUD completas.

## 🚀 Características Principales

* **Arquitectura Modular:** Separación clara de responsabilidades.
* **Conexión API Robusta:** Cliente HTTP con sistema de reintentos automáticos y manejo de errores (Status 404, 500, 503).
* **Seguridad:**
    * Login y Registro de usuarios locales.
    * Ocultamiento de caracteres al escribir contraseñas (`getpass`).
* **Persistencia Híbrida:**
    * Lectura de datos reales desde la API.
    * **Memoria Temporal:** Los nuevos registros creados se guardan en memoria local durante la sesión, permitiendo verlos en los listados junto con los datos de la API.
* **Interfaz de Usuario (UX):**
    * Tablas formateadas con `PrettyTable`.
    * Limpieza de pantalla y pausas para mejor legibilidad.
    * "Smart Edit": Al editar, permite dejar campos vacíos para mantener el valor original.

## 📋 Requisitos Previos
* Python 3.8 o superior.
* Conexión a Internet (para consumir JSONPlaceholder).

## 🛠️ Instalación y Configuración

1.  **Clonar o descargar el proyecto** en tu equipo.

2.  **Instalar dependencias:**
    El proyecto incluye un archivo de requerimientos para facilitar la instalación. Abre tu terminal en la carpeta del proyecto y ejecuta:

    ```bash
    pip install -r requirements.txt
    ```

3.  **Configurar Variables de Entorno:**
    Crea un archivo llamado `.env` en la raíz del proyecto y agrega la siguiente configuración:

    ```env
    API_URL=https://jsonplaceholder.typicode.com
    ```

## 📂 Estructura del Proyecto

```text
evaluacion3/
├── .env                       # Configuración de URL API
├── requirements.txt           # Lista de dependencias del proyecto
├── main.py                    # Punto de entrada (Login y Menú Principal)
├── modelos/
│   └── clases.py              # Definición de Objetos (User, Post, Comment)
├── negocio/
│   ├── negocio_posts.py       # Lógica CRUD de Posts
│   ├── negocio_users.py       # Lógica CRUD de Usuarios
│   └── negocio_comments.py    # Lógica CRUD de Comentarios
├── servicios/
│   └── cliente_api.py         # Motor de conexión HTTP (Requests + Reintentos)
├── interfaces_usuario/
│   └── menus.py               # Menús visuales y Tablas (PrettyTable)
└── auxiliares/
    └── seguridad.py           # Funciones de Hashing y Validación