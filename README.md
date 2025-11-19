# 🚀 DRF CRM: API de Alto Rendimiento para Análisis Masivo

Este proyecto implementa una API de gestión de relaciones con clientes (CRM) utilizando **Django Rest Framework (DRF)**, enfocada en la optimización del rendimiento para la consulta de bases de datos masivas. El objetivo principal es demostrar cómo acceder y filtrar rápidamente más de **500,000 registros** de interacciones.

## ⚙️ Stack Tecnológico

| Componente | Tecnología | Propósito |
| :--- | :--- | :--- |
| **Backend** | Python 3.11, Django 5.x, DRF | Lógica de negocio y servidor de API. |
| **Base de Datos** | PostgreSQL (Docker) | Almacenamiento escalable y rápido. |
| **Contenerización** | Docker y Docker Compose | Entorno de desarrollo aislado y portable. |
| **Optimización** | `select_related`, Paginación, `django-filter` | Alto rendimiento en consultas a datos masivos. |
| **Documentación** | `drf-spectacular` (Swagger UI) | Documentación automática y testing de API. |
| **Frontend** | Vue.js (Fase 5) | Consumir la API y visualizar los datos. |

## 🏗️ Arquitectura del Proyecto

El proyecto está dividido en dos servicios principales gestionados por `docker compose`:

1.  **`db`**: Contenedor de PostgreSQL (Puerto por defecto: 5432).
2.  **`backend`**: Contenedor de Django/DRF (Puerto expuesto: 8000).

## ⚡ Guía de Inicio Rápido (Backend)

Sigue estos pasos para levantar el entorno y poblar la base de datos con los registros masivos.

### 1. Levantar Contenedores

Ejecuta el siguiente comando en la raíz del proyecto para construir las imágenes y levantar los servicios:

```bash
docker compose up --build -d
```

### 2. Ejecutar Migraciones

Una vez que los contenedores estén listos, aplica las migraciones a la base de datos:

```bash
docker compose exec backend python manage.py migrate
```

### 3. Poblar la Base de Datos con Datos Masivos (500k Registros)

Utiliza el comando de gestión personalizado `populate_data.py` que creamos para cargar 500,000 interacciones de prueba:

```bash
docker compose exec backend python manage.py populate_data
*(Este proceso puede tardar unos minutos en ejecutarse)*
```

### 4. Crear Superusuario para Acceso a la API

Necesitas un usuario para autenticarte y acceder a los endpoints.

```bash
docker compose exec backend python manage.py createsuperuser
*(Ej: usuario `admin`, contraseña `admin123`)*
```

## 🔎 Endpoints y Documentación

La API está protegida por JWT. El flujo de acceso es el siguiente:

### A. Autenticación

| Ruta | Método | Descripción |
| :--- | :--- | :--- |
| `/api/token/` | `POST` | Obtener token de acceso JWT (con usuario y contraseña). |
| `/api/token/refresh/` | `POST` | Refrescar un token expirado. |

### B. Documentación (Swagger UI)

Accede a la documentación interactiva para probar todos los endpoints y filtros:

➡️ **URL:** `http://localhost:8000/api/schema/swagger/`

### C. Endpoints de Datos (Optimización)

Todos los endpoints están prefijados con `/api/v1/crm/`.

| Endpoint | Modelo | Optimización Aplicada |
| :--- | :--- | :--- |
| `/api/crm/companies/` | `Company` | Búsqueda por nombre. |
| `/api/crm/customers/` | `Customer` | `select_related` para Compañía y Representante. |
| `/api/crm/interactions/` | `Interaction` (500k) | **Paginación estricta (20/pág), `select_related` anidado, filtrado por tipo y cliente.** |

#### Ejemplo de Consulta Optimizado

Para consultar las interacciones, puedes usar los filtros de alto rendimiento:

# Obtener las 20 interacciones más recientes (por defecto)
http://localhost:8000/api/crm/interactions/

# Filtrar por tipo de interacción (e.g., solo llamadas)
http://localhost:8000/api/crm/interactions/?interaction_type=CALL

# Ordenar por fecha de forma ascendente
http://localhost:8000/api/crm/interactions/?ordering=interaction_date

## 🔍 Acceso a la Aplicación Completa

Con la implementación de Nginx como Reverse Proxy, el acceso a los servicios se unifica a través del puerto 80:

| Componente | URL | Descripción |
| :--- | :--- | :--- |
| **Frontend (Vue.js)** | `http://localhost/` | Panel de control para visualizar las interacciones. |
| **Documentación API** | `http://localhost/api/schema/swagger/` | Documentación Swagger accedida a través de Nginx. |

