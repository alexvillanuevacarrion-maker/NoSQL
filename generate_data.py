import csv
import random
import uuid
from datetime import datetime, timedelta

NUM_REGISTROS = 100
FILENAME = "earthquakes_data.csv"

paises_con_riesgo = [
    ("Japan", "Pacific Ring of Fire"), 
    ("Chile", "Nazca Plate Boundary"), 
    ("Indonesia", "Sunda Megathrust"), 
    ("USA", "San Andreas Fault"), 
    ("Italy", "Apennine Fault")
]

def generar_fecha():
    start_date = datetime(2010, 1, 1)
    end_date = datetime(2024, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    return start_date + timedelta(days=random_number_of_days)

print(f"Generando {NUM_REGISTROS} registros sísmicos sintéticos...")

with open(FILENAME, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow([
        'eq_id', 'country', 'region', 'seismic_zone', 
        'latitude', 'longitude', 'depth_km', 
        'magnitude_mw', 'tsunami_potential', 'event_time'
    ])

    for i in range(NUM_REGISTROS):
        if i < 20: 
            pais, zona = "Japan", "Pacific Ring of Fire"
            magnitud = round(random.uniform(7.0, 9.5), 2)
            tsunami = True
            anio = random.randint(2016, 2024)
            fecha = datetime(anio, random.randint(1, 12), random.randint(1, 28))
        else:
            pais, zona = random.choice(paises_con_riesgo)
            magnitud = round(random.uniform(2.5, 6.9), 2)
            tsunami = random.choice([True, False])
            fecha = generar_fecha()

        registro = [
            str(uuid.uuid4()),                  # eq_id
            pais,                               # country
            f"Region {random.randint(1, 50)}",  # region
            zona,                               # seismic_zone (Tu nuevo campo)
            round(random.uniform(-90, 90), 4),  # latitude
            round(random.uniform(-180, 180), 4),# longitude
            round(random.uniform(5.0, 700.0), 2),# depth_km
            magnitud,                           # magnitude_mw
            tsunami,                            # tsunami_potential
            fecha.strftime("%Y-%m-%d %H:%M:%S") # event_time
        ]
        
        writer.writerow(registro)

print(f"Archivo '{FILENAME}' generado exitosamente.")