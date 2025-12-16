import csv
from datetime import datetime
from cassandra.cluster import Cluster
from cassandra.query import BatchStatement, SimpleStatement

CSV_FILE = 'earthquakes_data.csv'
KEYSPACE = 'practica_nosql'
CLUSTER_IPS = ['127.0.0.1']

def str_to_bool(s):
    return s.lower() in ['true', '1', 't', 'y', 'yes']

def main():
    print("Conectando a Cassandra...")
    cluster = Cluster(CLUSTER_IPS)
    session = cluster.connect()

    session.execute(f"CREATE KEYSPACE IF NOT EXISTS {KEYSPACE} WITH replication = {{'class': 'SimpleStrategy', 'replication_factor': 1}}")
    session.set_keyspace(KEYSPACE)

    query1 = """
        INSERT INTO earthquakes_by_year 
        (year, country, eq_id, region, seismic_zone, magnitude_mw, tsunami_potential, event_time)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """
    stmt_year = session.prepare(query1)

    query2 = """
        INSERT INTO earthquakes_by_country 
        (country, magnitude_mw, tsunami_potential, eq_id, year, region, seismic_zone, event_time, depth_km)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    stmt_country = session.prepare(query2)

    print(f"Leyendo {CSV_FILE} e insertando datos...")
    
    count = 0
    
    with open(CSV_FILE, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            try:
                eq_id = row['eq_id']
                country = row['country']
                region = row['region']
                seismic_zone = row['seismic_zone']
                depth_km = float(row['depth_km'])
                magnitude_mw = float(row['magnitude_mw'])
                tsunami_potential = str_to_bool(row['tsunami_potential'])
                
                event_time = datetime.strptime(row['event_time'], "%Y-%m-%d %H:%M:%S")
                year = event_time.year

                session.execute(stmt_year, (
                    year, country, eq_id, region, seismic_zone, magnitude_mw, tsunami_potential, event_time
                ))
                session.execute(stmt_country, (
                    country, magnitude_mw, tsunami_potential, eq_id, year, region, seismic_zone, event_time, depth_km
                ))

                count += 1
                if count % 10 == 0:
                    print(f"Insertados {count} registros...")

            except Exception as e:
                print(f"Error insertando fila {row}: {e}")

    print(f"--- Proceso finalizado. Total insertados: {count} ---")
    cluster.shutdown()

if __name__ == "__main__":
    main()