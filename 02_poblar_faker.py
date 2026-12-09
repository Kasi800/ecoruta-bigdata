"""
=============================================================================
PROVIDERS DE FAKER UTILIZADOS EN ESTE SCRIPT (12 PROVIDERS DISTINTOS):
1.  fake.first_name()          -> Provider: person (Nombres de usuarios)
2.  fake.last_name()           -> Provider: person (Apellidos de usuarios)
3.  fake.unique.email()        -> Provider: internet (Correos electrónicos únicos)
4.  fake.phone_number()        -> Provider: phone_number (Teléfonos de contacto)
5.  fake.date_between()        -> Provider: date_time (Fechas de registro e instalación)
6.  fake.date_time_this_year() -> Provider: date_time (Timestamps de rutas y lecturas IoT)
7.  fake.sha256()              -> Provider: misc (Hash anonimizado de matrículas)
8.  fake.city_suffix() / city()-> Provider: address (Nombres de barrios de origen)
9.  fake.postcode()            -> Provider: address (Códigos postales de las zonas)
10. fake.street_address()      -> Provider: address (Direcciones de comercios aliados)
11. fake.company()             -> Provider: company (Nombres de comercios locales)
12. fake.bothify()             -> Provider: misc/python (Códigos de cupón, aulas y CIF)
=============================================================================
"""

import random
import mysql.connector
import psycopg2
from faker import Faker

fake = Faker("es_ES")
Faker.seed(42)
random.seed(42)

def generar_dataset():
    roles = [
        (1, "Alumno", "Estudiante matriculado en el instituto"),
        (2, "Docente", "Profesorado del centro educativo"),
        (3, "Personal PAS", "Personal de administración y servicios"),
        (4, "Vecino Colaborador", "Residente del barrio adherido a movilidad compartida")
    ]

    departamentos = [
        (1, "Informática y Comunicaciones", "Edificio A"),
        (2, "Ciencias Experimentales", "Edificio B"),
        (3, "Humanidades y Ciencias Sociales", "Edificio C"),
        (4, "Tecnología Industrial", "Taller Norte"),
        (5, "Administración y Dirección", "Edificio Principal")
    ]

    usuarios = []
    for i in range(1, 61):
        usuarios.append((
            i,
            random.choice([1, 1, 1, 2, 3, 4]),
            random.randint(1, 5),
            fake.first_name(),
            fake.last_name(),
            fake.unique.email(),
            fake.phone_number(),
            random.randint(50, 1500),
            fake.date_between(start_date="-2y", end_date="today")
        ))

    vehiculos = []
    modelos = ["Toyota Yaris Hybrid", "Seat Ibiza", "Renault Zoe EV", "Hyundai Kona", "Bicicleta Eléctrica", "Patinete Xiaomi Pro"]
    combustibles = ["Híbrido", "Gasolina", "Eléctrico", "Cero Emisiones"]
    for i in range(1, 31):
        vehiculos.append((
            i,
            random.randint(1, 60),
            fake.sha256()[:32],
            random.choice(modelos),
            random.choice(combustibles),
            random.randint(1, 4)
        ))

    zonas_origen = []
    for i in range(1, 11):
        zonas_origen.append((
            i,
            f"Barrio {fake.city()}",
            fake.postcode(),
            round(random.uniform(1.2, 18.5), 2)
        ))

    rutas = []
    modos = ["Carpooling", "Bicicleta", "A pie en grupo", "Autobús Urbano"]
    estados = ["Completada", "Completada", "Completada", "Programada"]
    for i in range(1, 101):
        dist = round(random.uniform(1.5, 15.0), 2)
        rutas.append((
            i,
            random.randint(1, 60),
            random.randint(1, 10),
            fake.date_time_this_year(),
            random.choice(modos),
            round(dist * 0.18, 2),
            random.choice(estados)
        ))

    reservas_ruta = []
    for i in range(1, 151):
        reservas_ruta.append((
            i,
            random.randint(1, 100),
            random.randint(1, 60),
            fake.date_time_this_year(),
            random.choice([True, True, False])
        ))

    aulas = []
    for i in range(1, 16):
        aulas.append((
            i,
            random.randint(1, 5),
            fake.bothify(text="AULA-##?").upper(),
            random.randint(0, 3),
            random.choice([25, 30, 35, 60])
        ))

    sensores_iot = []
    tipos_sensor = ["Medidor Eléctrico Smart", "Sensor Ambiental CO2/Temp", "Detector Presencia IR"]
    for i in range(1, 31):
        sensores_iot.append((
            i,
            random.randint(1, 15),
            fake.bothify(text="IOT-MOD-###"),
            random.choice(tipos_sensor),
            fake.date_between(start_date="-1y", end_date="today")
        ))

    lecturas_energia = []
    for i in range(1, 251):
        lecturas_energia.append((
            i,
            random.randint(1, 30),
            fake.date_time_this_year(),
            round(random.uniform(0.25, 14.80), 3),
            round(random.uniform(18.0, 27.5), 1),
            random.randint(0, 32)
        ))

    comercios_aliados = []
    categorias = ["Papelería y Librería", "Cafetería Saludable", "Taller Bicicletas", "Deportes", "Alimentación Bio"]
    for i in range(1, 11):
        comercios_aliados.append((
            i,
            fake.company(),
            random.choice(categorias),
            fake.street_address(),
            fake.bothify(text="B########")
        ))

    recompensas = []
    titulos = ["Descuento 15% material escolar", "Café + Tostada Eco", "Revisión gratuita bicicleta", "Bono 5€ librería", "Botella térmica reutilizable"]
    for i in range(1, 21):
        recompensas.append((
            i,
            random.randint(1, 10),
            random.choice(titulos),
            random.choice([100, 150, 250, 400, 500]),
            random.randint(5, 50)
        ))

    canjes_puntos = []
    for i in range(1, 81):
        canjes_puntos.append((
            i,
            random.randint(1, 60),
            random.randint(1, 20),
            fake.date_time_this_year(),
            fake.bothify(text="ECO-????-####").upper()
        ))

    return {
        "roles": roles,
        "departamentos": departamentos,
        "usuarios": usuarios,
        "vehiculos": vehiculos,
        "zonas_origen": zonas_origen,
        "rutas": rutas,
        "reservas_ruta": reservas_ruta,
        "aulas": aulas,
        "sensores_iot": sensores_iot,
        "lecturas_energia": lecturas_energia,
        "comercios_aliados": comercios_aliados,
        "recompensas": recompensas,
        "canjes_puntos": canjes_puntos
    }

def insertar_datos(cursor, placeholder, data):
    queries = {
        "roles": f"INSERT INTO roles VALUES ({placeholder}, {placeholder}, {placeholder})",
        "departamentos": f"INSERT INTO departamentos VALUES ({placeholder}, {placeholder}, {placeholder})",
        "usuarios": f"INSERT INTO usuarios VALUES ({', '.join([placeholder]*9)})",
        "vehiculos": f"INSERT INTO vehiculos VALUES ({', '.join([placeholder]*6)})",
        "zonas_origen": f"INSERT INTO zonas_origen VALUES ({', '.join([placeholder]*4)})",
        "rutas": f"INSERT INTO rutas VALUES ({', '.join([placeholder]*7)})",
        "reservas_ruta": f"INSERT INTO reservas_ruta VALUES ({', '.join([placeholder]*5)})",
        "aulas": f"INSERT INTO aulas VALUES ({', '.join([placeholder]*5)})",
        "sensores_iot": f"INSERT INTO sensores_iot VALUES ({', '.join([placeholder]*5)})",
        "lecturas_energia": f"INSERT INTO lecturas_energia VALUES ({', '.join([placeholder]*6)})",
        "comercios_aliados": f"INSERT INTO comercios_aliados VALUES ({', '.join([placeholder]*5)})",
        "recompensas": f"INSERT INTO recompensas VALUES ({', '.join([placeholder]*5)})",
        "canjes_puntos": f"INSERT INTO canjes_puntos VALUES ({', '.join([placeholder]*5)})",
    }
    for tabla, sql in queries.items():
        cursor.executemany(sql, data[tabla])

if __name__ == "__main__":
    dataset = generar_dataset()

    # 1. Poblar MySQL
    conn_my = mysql.connector.connect(host="localhost", port=3306, user="ecoruta_user", password="ecoruta_pass", database="ecoruta_mysql")
    cur_my = conn_my.cursor()
    insertar_datos(cur_my, "%s", dataset)
    conn_my.commit()
    conn_my.close()
    print("[OK] MySQL poblado con Faker.")

    # 2. Poblar MariaDB
    conn_ma = mysql.connector.connect(host="localhost", port=3307, user="ecoruta_user", password="ecoruta_pass", database="ecoruta_mariadb")
    cur_ma = conn_ma.cursor()
    insertar_datos(cur_ma, "%s", dataset)
    conn_ma.commit()
    conn_ma.close()
    print("[OK] MariaDB poblado con Faker.")

    # 3. Poblar PostgreSQL
    conn_pg = psycopg2.connect(host="localhost", port=5432, user="ecoruta_user", password="ecoruta_pass", dbname="ecoruta_postgres")
    cur_pg = conn_pg.cursor()
    insertar_datos(cur_pg, "%s", dataset)
    conn_pg.commit()
    conn_pg.close()
    print("[OK] PostgreSQL poblado con Faker.")