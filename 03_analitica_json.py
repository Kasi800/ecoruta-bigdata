import json
from decimal import Decimal
import mysql.connector
import psycopg2

def serializar_valores(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    return str(obj)

def analizar_mysql_movilidad():
    """
    CONSULTA 1 (MySQL): Impacto ambiental y tasa de ocupación por barrio y rol.
    Une 4 tablas: rutas + zonas_origen + usuarios + roles.
    """
    conn = mysql.connector.connect(host="localhost", port=3306, user="ecoruta_user", password="ecoruta_pass", database="ecoruta_mysql")
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT 
            z.nombre_barrio AS barrio_origen,
            r_rol.nombre_rol AS perfil_conductor,
            COUNT(r.id_ruta) AS total_viajes_completados,
            ROUND(SUM(r.co2_ahorrado_kg), 2) AS total_co2_ahorrado_kg,
            ROUND(AVG(z.distancia_km), 2) AS distancia_media_km
        FROM rutas r
        INNER JOIN zonas_origen z ON r.id_zona_origen = z.id_zona
        INNER JOIN usuarios u ON r.id_conductor = u.id_usuario
        INNER JOIN roles r_rol ON u.id_rol = r_rol.id_rol
        WHERE r.estado = 'Completada'
        GROUP BY z.nombre_barrio, r_rol.nombre_rol
        ORDER BY total_co2_ahorrado_kg DESC
        LIMIT 10;
    """
    cursor.execute(query)
    resultados = cursor.fetchall()
    conn.close()

    salida = {
        "base_datos": "MySQL (ecoruta_mysql)",
        "indicador_analitico": "Top 10 Corredores de Movilidad Sostenible y Ahorro de CO2 por Barrio y Rol",
        "tablas_unidas": ["rutas", "zonas_origen", "usuarios", "roles"],
        "justificacion_negocio": (
            "Permite al instituto y al ayuntamiento identificar qué barrios aportan mayor ahorro de emisiones "
            "y qué colectivos (alumnos, docentes o vecinos) lideran la movilidad compartida, facilitando la "
            "planificación de nuevos carriles bici o paradas de autobús escolar."
        ),
        "datos": resultados
    }
    with open("analitica_mysql_movilidad.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, indent=4, ensure_ascii=False, default=serializar_valores)
    print("[OK] Generado analitica_mysql_movilidad.json")

def analizar_postgres_eficiencia_energetica():
    """
    CONSULTA 2 (PostgreSQL): Detección de derroche energético en aulas con baja ocupación.
    Une 4 tablas: lecturas_energia + sensores_iot + aulas + departamentos.
    """
    conn = psycopg2.connect(host="localhost", port=5432, user="ecoruta_user", password="ecoruta_pass", dbname="ecoruta_postgres")
    cursor = conn.cursor()
    query = """
        SELECT 
            d.nombre AS departamento,
            d.edificio,
            a.codigo_aula,
            COUNT(l.id_lectura) AS alertas_derroche,
            ROUND(AVG(l.consumo_kwh), 3) AS consumo_medio_kwh,
            ROUND(AVG(l.ocupacion_detectada), 1) AS ocupacion_media_personas
        FROM lecturas_energia l
        INNER JOIN sensores_iot s ON l.id_sensor = s.id_sensor
        INNER JOIN aulas a ON s.id_aula = a.id_aula
        INNER JOIN departamentos d ON a.id_departamento = d.id_departamento
        WHERE l.ocupacion_detectada < 5 AND l.consumo_kwh > 6.0
        GROUP BY d.nombre, d.edificio, a.codigo_aula
        ORDER BY consumo_medio_kwh DESC
        LIMIT 10;
    """
    cursor.execute(query)
    columnas = [desc[0] for desc in cursor.description]
    resultados = [dict(zip(columnas, fila)) for fila in cursor.fetchall()]
    conn.close()

    salida = {
        "base_datos": "PostgreSQL (ecoruta_postgres)",
        "indicador_analitico": "Auditoría de Ineficiencia Energética: Aulas con Alto Consumo y Baja Ocupación",
        "tablas_unidas": ["lecturas_energia", "sensores_iot", "aulas", "departamentos"],
        "justificacion_negocio": (
            "Detecta patrones anómalos donde los equipos informáticos o de climatización permanecen encendidos "
            "consumiendo más de 6 kWh con menos de 5 personas en el aula. Es clave para reducir la factura "
            "eléctrica del instituto mediante apagados automatizados."
        ),
        "datos": resultados
    }
    with open("analitica_postgres_energia.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, indent=4, ensure_ascii=False, default=serializar_valores)
    print("[OK] Generado analitica_postgres_energia.json")

def analizar_mariadb_economia_circular():
    """
    CONSULTA 3 (MariaDB): Impacto en el comercio local y retorno de la gamificación verde.
    Une 4 tablas: canjes_puntos + recompensas + comercios_aliados + usuarios.
    """
    conn = mysql.connector.connect(host="localhost", port=3307, user="ecoruta_user", password="ecoruta_pass", database="ecoruta_mariadb")
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT 
            c.nombre_comercio,
            c.categoria,
            COUNT(cp.id_canje) AS total_cupones_canjeados,
            SUM(rec.coste_ecopuntos) AS ecopuntos_invertidos,
            COUNT(DISTINCT u.id_usuario) AS clientes_unicos_comunidad
        FROM canjes_puntos cp
        INNER JOIN recompensas rec ON cp.id_recompensa = rec.id_recompensa
        INNER JOIN comercios_aliados c ON rec.id_comercio = c.id_comercio
        INNER JOIN usuarios u ON cp.id_usuario = u.id_usuario
        GROUP BY c.nombre_comercio, c.categoria
        ORDER BY ecopuntos_invertidos DESC;
    """
    cursor.execute(query)
    resultados = cursor.fetchall()
    conn.close()

    salida = {
        "base_datos": "MariaDB (ecoruta_mariadb)",
        "indicador_analitico": "Retorno de Economía Circular y Tráfico Generado hacia Comercios Locales",
        "tablas_unidas": ["canjes_puntos", "recompensas", "comercios_aliados", "usuarios"],
        "justificacion_negocio": (
            "Demuestra con métricas reales el retorno de inversión (ROI) para los comercios del barrio patrocinadores "
            "de la plataforma, cuantificando cuántos miembros de la comunidad educativa acuden a consumir gracias "
            "al sistema de incentivos sostenibles."
        ),
        "datos": resultados
    }
    with open("analitica_mariadb_comercios.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, indent=4, ensure_ascii=False, default=serializar_valores)
    print("[OK] Generado analitica_mariadb_comercios.json")

if __name__ == "__main__":
    analizar_mysql_movilidad()
    analizar_postgres_eficiencia_energetica()
    analizar_mariadb_economia_circular()