import os
import time
from api_request import mock_weather_data  # keep your existing import

def connect_to_db(retries: int = 8, delay: int = 3):
    """
    Connect to Postgres using environment variables with retries.
    Defaults assume Postgres is reachable at container name 'postgres_container' on port 5432.
    """
    # Delay importing the driver until runtime (keeps DAG parse safe)
    import psycopg2
    from psycopg2 import OperationalError

    db_url = os.getenv('DB_URL')
    if db_url:
        for attempt in range(1, retries + 1):
            try:
                conn = psycopg2.connect(dsn=db_url, connect_timeout=5)
                return conn
            except OperationalError as e:
                print(f"[DB connect attempt {attempt}/{retries}] failed: {e}")
                if attempt == retries:
                    raise
                time.sleep(delay)

    
    host = os.getenv('DB_HOST', 'postgres_container')   # default to container name
    port = int(os.getenv('DB_PORT', 5432))
    dbname = os.getenv('DB_NAME', 'db')
    user = os.getenv('DB_USER', 'db_user')
    password = os.getenv('DB_PASS', 'db_password')

    for attempt in range(1, retries + 1):
        try:
            conn = psycopg2.connect(
                host=host,
                port=port,
                dbname=dbname,
                user=user,
                password=password,
                connect_timeout=5
            )
            print(f"Connected to DB at {host}:{port}/{dbname}")
            return conn
        except OperationalError as e:
            print(f"[DB connect attempt {attempt}/{retries}] failed: {e}")
            if attempt == retries:
                raise
            time.sleep(delay)


def create_table(conn):
    print("Creating schema/table if they don't exist")
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.row_weather_data (
               id SERIAL PRIMARY KEY,
               city TEXT,
               temperature FLOAT,
               weather_descriptions TEXT,
               wind_speed FLOAT,
               time TIMESTAMP,
               inserted_at TIMESTAMP DEFAULT NOW(),
               utc_offset TEXT
            );
        """)
        conn.commit()
        print("Table ready")
    except Exception as e:
        print('Error creating a table', e)
        raise


def insert_records(conn, data):
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dev.row_weather_data(
               city,
               temperature,
               weather_descriptions,
               wind_speed,
               time,
               inserted_at,
               utc_offset
            ) VALUES(%s, %s, %s, %s, %s, NOW(), %s)
        """, (
            location['name'],
            weather.get('temperature'),
            weather.get('weather_descriptions', [''])[0],
            weather.get('wind_speed'),
            location.get('localtime'),
            location.get('utc_offset')
        ))
        conn.commit()
        print('Data successfully inserted')
    except Exception as e:
        print('Error inserting', e)
        raise


def main():
    conn = None
    try:
        data = mock_weather_data()
        conn = connect_to_db()
        create_table(conn)
        insert_records(conn, data)
    except Exception as e:
        print(f'Error occured during execution: {e}')
        raise
    finally:
        if conn:
            conn.close()
            print('Database connection closed')