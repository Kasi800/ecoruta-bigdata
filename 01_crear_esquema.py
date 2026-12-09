import mysql.connector
import psycopg2

DDL_TABLES = [
    """
    CREATE TABLE IF NOT EXISTS roles (
        id_rol INT PRIMARY KEY,
        nombre_rol VARCHAR(50) NOT NULL,
        descripcion VARCHAR(200)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS departamentos (
        id_departamento INT PRIMARY KEY,
        nombre VARCHAR(100) NOT NULL,
        edificio VARCHAR(50)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS usuarios (
        id_usuario INT PRIMARY KEY,
        id_rol INT,
        id_departamento INT,
        nombre VARCHAR(80) NOT NULL,
        apellidos VARCHAR(100) NOT NULL,
        email VARCHAR(120) UNIQUE NOT NULL,
        telefono VARCHAR(30),
        ecopuntos_saldo INT DEFAULT 0,
        fecha_registro DATE,
        FOREIGN KEY (id_rol) REFERENCES roles(id_rol),
        FOREIGN KEY (id_departamento) REFERENCES departamentos(id_departamento)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS vehiculos (
        id_vehiculo INT PRIMARY KEY,
        id_usuario INT,
        matricula_hash VARCHAR(64) NOT NULL,
        modelo VARCHAR(80),
        tipo_combustible VARCHAR(40),
        plazas_disponibles INT,
        FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS zonas_origen (
        id_zona INT PRIMARY KEY,
        nombre_barrio VARCHAR(100) NOT NULL,
        codigo_postal VARCHAR(10),
        distancia_km DECIMAL(5,2)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS rutas (
        id_ruta INT PRIMARY KEY,
        id_conductor INT,
        id_zona_origen INT,
        fecha_hora_salida TIMESTAMP,
        tipo_movilidad VARCHAR(50),
        co2_ahorrado_kg DECIMAL(6,2),
        estado VARCHAR(30),
        FOREIGN KEY (id_conductor) REFERENCES usuarios(id_usuario),
        FOREIGN KEY (id_zona_origen) REFERENCES zonas_origen(id_zona)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS reservas_ruta (
        id_reserva INT PRIMARY KEY,
        id_ruta INT,
        id_pasajero INT,
        fecha_reserva TIMESTAMP,
        asistencia_confirmada BOOLEAN,
        FOREIGN KEY (id_ruta) REFERENCES rutas(id_ruta),
        FOREIGN KEY (id_pasajero) REFERENCES usuarios(id_usuario)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS aulas (
        id_aula INT PRIMARY KEY,
        id_departamento INT,
        codigo_aula VARCHAR(20) NOT NULL,
        planta INT,
        capacidad_maxima INT,
        FOREIGN KEY (id_departamento) REFERENCES departamentos(id_departamento)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS sensores_iot (
        id_sensor INT PRIMARY KEY,
        id_aula INT,
        modelo_sensor VARCHAR(60),
        tipo_medicion VARCHAR(50),
        fecha_instalacion DATE,
        FOREIGN KEY (id_aula) REFERENCES aulas(id_aula)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS lecturas_energia (
        id_lectura INT PRIMARY KEY,
        id_sensor INT,
        timestamp_lectura TIMESTAMP,
        consumo_kwh DECIMAL(7,3),
        temperatura_c DECIMAL(4,1),
        ocupacion_detectada INT,
        FOREIGN KEY (id_sensor) REFERENCES sensores_iot(id_sensor)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS comercios_aliados (
        id_comercio INT PRIMARY KEY,
        nombre_comercio VARCHAR(100) NOT NULL,
        categoria VARCHAR(60),
        direccion VARCHAR(150),
        cif VARCHAR(20)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS recompensas (
        id_recompensa INT PRIMARY KEY,
        id_comercio INT,
        titulo VARCHAR(120) NOT NULL,
        coste_ecopuntos INT,
        stock_disponible INT,
        FOREIGN KEY (id_comercio) REFERENCES comercios_aliados(id_comercio)
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS canjes_puntos (
        id_canje INT PRIMARY KEY,
        id_usuario INT,
        id_recompensa INT,
        fecha_canje TIMESTAMP,
        codigo_cupon VARCHAR(40),
        FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario),
        FOREIGN KEY (id_recompensa) REFERENCES recompensas(id_recompensa)
    );
    """
]

def ejecutar_ddl_mysql_mariadb(port, db_name):
    conn = mysql.connector.connect(
        host="localhost", port=port, user="ecoruta_user", password="ecoruta_pass", database=db_name
    )
    cursor = conn.cursor()
    for ddl in DDL_TABLES:
        cursor.execute(ddl)
    conn.commit()
    cursor.close()
    conn.close()
    print(f"[OK] Tablas creadas en {db_name} (puerto {port})")

def ejecutar_ddl_postgres():
    conn = psycopg2.connect(
        host="localhost", port=5432, user="ecoruta_user", password="ecoruta_pass", dbname="ecoruta_postgres"
    )
    cursor = conn.cursor()
    for ddl in DDL_TABLES:
        cursor.execute(ddl)
    conn.commit()
    cursor.close()
    conn.close()
    print("[OK] Tablas creadas en ecoruta_postgres (puerto 5432)")

if __name__ == "__main__":
    ejecutar_ddl_mysql_mariadb(3306, "ecoruta_mysql")
    ejecutar_ddl_mysql_mariadb(3307, "ecoruta_mariadb")
    ejecutar_ddl_postgres()