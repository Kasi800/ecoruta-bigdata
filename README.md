# 🌱 EcoRuta Campus — Plataforma Inteligente de Movilidad Sostenible y Eficiencia Energética

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![MariaDB](https://img.shields.io/badge/MariaDB-10.11-003545?style=for-the-badge&logo=mariadb&logoColor=white)

## 📋 Descripción del Proyecto

**EcoRuta Campus** es una solución de negocio basada en **Big Data e IoT** diseñada para optimizar la movilidad diaria de la comunidad educativa (alumnado, profesorado, personal PAS y vecinos del barrio) y reducir el consumo energético de las aulas del instituto mediante sensórica inteligente y gamificación verde con comercios locales.

Este repositorio contiene la **arquitectura práctica de datos**, incluyendo el despliegue contenerizado de tres motores de bases de datos relacionales con volúmenes persistentes, la generación automática del esquema Entidad-Relación (13 tablas), la ingesta masiva de datos sintéticos mediante `Faker` y la extracción de indicadores clave de negocio en formato `.json`.

---

## 📁 Estructura del Repositorio

```text
ecoruta-bigdata/
├── docker/
│   ├── mysql/
│   │   └── Dockerfile          # Imagen personalizada de MySQL 8.0
│   ├── postgres/
│   │   └── Dockerfile          # Imagen personalizada de PostgreSQL 15
│   └── mariadb/
│       └── Dockerfile          # Imagen personalizada de MariaDB 10.11
├── docker-compose.yml          # Orquestación de los 3 contenedores y volúmenes persistentes
├── requirements.txt            # Dependencias de Python (conectores SQL y Faker)
├── 01_crear_esquema.py         # Creación automática de las 13 tablas en las 3 bases de datos
├── 02_poblar_faker.py          # Poblado de datos sintéticos usando 12 providers de Faker
├── 03_analitica_json.py        # Consultas JOIN complejas y exportación a 3 archivos JSON
├── analitica_mysql_movilidad.json
├── analitica_postgres_energia.json
├── analitica_mariadb_comercios.json
└── README.md
```

---

## 🗄️ Modelo Entidad-Relación (13 Tablas)

El modelo relacional se estructura en **13 tablas normalizadas** que cubren tres áreas operativas del negocio:
1. **Movilidad y Usuarios:** `roles`, `departamentos`, `usuarios`, `vehiculos`, `zonas_origen`, `rutas`, `reservas_ruta`.
2. **Monitorización IoT del Instituto:** `aulas`, `sensores_iot`, `lecturas_energia`.
3. **Economía Circular y Recompensas:** `comercios_aliados`, `recompensas`, `canjes_puntos`.

---

## 🚀 Guía de Despliegue y Ejecución

### 1. Levantar los contenedores Docker
Asegúrate de tener **Docker** y **Docker Compose** instalados y ejecuta desde la raíz del proyecto:

```bash
docker-compose up -d --build
```

Esto desplegará tres instancias independientes con volúmenes persistentes (`mysql_data`, `postgres_data`, `mariadb_data`):

| Motor de Base de Datos | Contenedor | Puerto Local | Base de Datos | Usuario | Contraseña |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **MySQL 8.0** | `ecoruta_mysql` | `3306` | `ecoruta_mysql` | `ecoruta_user` | `ecoruta_pass` |
| **PostgreSQL 15** | `ecoruta_postgres` | `5432` | `ecoruta_postgres` | `ecoruta_user` | `ecoruta_pass` |
| **MariaDB 10.11** | `ecoruta_mariadb` | `3307` | `ecoruta_mariadb` | `ecoruta_user` | `ecoruta_pass` |

*(Puedes utilizar estos mismos parámetros para conectar los tres motores en **DBeaver** y visualizar los diagramas ER generados).*

### 2. Instalar dependencias de Python
Crea un entorno virtual (opcional) e instala las librerías necesarias:

```bash
pip install -r requirements.txt
```

### 3. Crear las tablas en las 3 bases de datos
Ejecuta el script DDL que construye el esquema completo en MySQL, PostgreSQL y MariaDB simultáneamente:

```bash
python 01_crear_esquema.py
```

### 4. Poblar las bases de datos con datos sintéticos (`Faker`)
Ejecuta el script de ingesta que utiliza **12 providers distintos de Faker** (`person`, `internet`, `phone_number`, `date_time`, `misc`, `address`, `company`, etc.) documentados en la cabecera del archivo:

```bash
python 02_poblar_faker.py
```

### 5. Generar los informes analíticos en JSON
Ejecuta el script de analítica para lanzar tres consultas `JOIN` multitabla distintas (una por cada motor) y generar los ficheros `.json` con los KPIs de negocio:

```bash
python 03_analitica_json.py
```

---

## 📊 Resumen de los Archivos JSON Generados

Cada fichero `.json` extrae métricas estratégicas cruzando **4 tablas distintas** sin volcar registros en bruto:

* **`analitica_mysql_movilidad.json`** *(MySQL)*: Cruza `rutas`, `zonas_origen`, `usuarios` y `roles` para calcular el ahorro total de $CO_2$ y los corredores de transporte más eficientes por barrio y perfil educativo.
* **`analitica_postgres_energia.json`** *(PostgreSQL)*: Cruza `lecturas_energia`, `sensores_iot`, `aulas` y `departamentos` para detectar aulas con alto consumo eléctrico (> 6 kWh) y baja ocupación (< 5 personas), identificando fugas energéticas en el centro.
* **`analitica_mariadb_comercios.json`** *(MariaDB)*: Cruza `canjes_puntos`, `recompensas`, `comercios_aliados` y `usuarios` para medir el retorno de inversión (ROI) y el flujo de clientes llevado al comercio local mediante el sistema de ecopuntos.