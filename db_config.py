import mysql.connector

def make_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='actowiz',
        database='wendy_db'
    )
    return conn
def create_table(table_name):
    q=f"""
        create table if not exists {table_name} (
        id  INT PRIMARY KEY AUTO_INCREMENT,
        Name  VARCHAR(100)  NOT NULL,
        MapUrl VARCHAR(100),
        street VARCHAR(500),
        city VARCHAR(100),
        postalCode bigint,
        country VARCHAR(100),
        Phone VARCHAR(500),
        DeliveryOption TEXT,
        Services TEXT,
        Restimings TEXT,
        driveThroughtimings TEXT
        )
        """
    conn = make_connection()
    cursor = conn.cursor()
    cursor.execute(q)
    conn.commit()
    conn.close()

def insert_into_db(table_name: str, data: list):

    rows = [item.model_dump() for item in data]

    cols = ", ".join(rows[0].keys())
    placeholders = ", ".join(['%s'] * len(rows[0]))
    q = f"INSERT INTO {table_name} ({cols}) VALUES ({placeholders})"
    values = [tuple(row.values()) for row in rows]
    conn = make_connection()
    cursor = conn.cursor()
    cursor.executemany(q, values)
    conn.commit()