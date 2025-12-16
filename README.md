## Práctica NoSQL

### Instalación de Cassandra

```bash 
docker run --name cassandra-practica -p 9042:9042 -v cassandra_data:/var/lib/cassandra -d cassandra:latest
```

### Generación de datos
```bash
python generate_data.py
```

### Guardado de datos en Cassandra
```bash
python save_data_cassadra.py
```

### Creación de las tablas en Cassandra

```text
CREATE KEYSPACE IF NOT EXISTS practica_nosql 
WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};

USE practica_nosql;

CREATE TABLE IF NOT EXISTS earthquakes_by_year (
    year int,
    country text,
    eq_id text,
    region text,
    seismic_zone text,
    magnitude_mw double,
    tsunami_potential boolean,
    event_time timestamp,
    PRIMARY KEY ((year), country, eq_id)
);

CREATE TABLE earthquakes_by_country (
    country text,
    magnitude_mw double,
    tsunami_potential boolean,
    eq_id text,
    year int,
    region text,
    seismic_zone text,
    event_time timestamp,
    depth_km double,
    PRIMARY KEY ((country), magnitude_mw, tsunami_potential, eq_id)
) WITH CLUSTERING ORDER BY (magnitude_mw DESC, tsunami_potential ASC, eq_id ASC);
```

### Sentencias para modificar registros
```text
UPDATE earthquakes_by_year
SET seismic_zone = 'PACIFIC RING OF FIRE'
WHERE year = 2024 
  AND country = 'Japan' 
  AND eq_id = '550e8400-e29b-41d4-a716-446655440000';

UPDATE earthquakes_by_country
SET seismic_zone = 'PACIFIC RING OF FIRE'
WHERE country = 'Japan' 
  AND magnitude_mw = 7.5 
  AND tsunami_potential = true 
  AND eq_id = '550e8400-e29b-41d4-a716-446655440000';
```
### Consultas
Activar la sesión de Cassandra
```bash
cqlsh
```

Seleccionar el keyspace
```bash
use practica_nosql;
```

Activar el tiempo de ejecución de las consultas
```bash
TRACING ON; 
```

1. Filtrando por el año del evento mayor de 2015
```text
SELECT * FROM earthquakes_by_year 
WHERE year > 2015 
ALLOW FILTERING;
```
Tiempo de ejecución: 18714 ms

2. Filtrando que el país donde ocurrió empiece por “Japa…”
```text
SELECT * FROM earthquakes_by_year 
WHERE year = 2024 AND country >= 'Japa' AND country < 'Japb';
```
Tiempo de ejecución: 10352 ms

3. Mostrar todos los terremotos con magnitud superior a 7.0
```text
SELECT * FROM earthquakes_by_country 
WHERE country = 'Japan' 
  AND magnitude_mw > 7.0;
```
Tiempo de ejecución: 9656 ms

4. Incluir sólo los que presenten riesgo potencial de tsunami
```text
SELECT * FROM earthquakes_by_country 
WHERE country = 'Japan' 
  AND magnitude_mw > 7.0 
  AND tsunami_potential = true 
ALLOW FILTERING;
```
Tiempo de ejecución: 12788 ms