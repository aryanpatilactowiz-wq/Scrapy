import mysql.connector


def get_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="kia_store"
    )

    return connection

def get_state_city_urls():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, state_name, city_name, url
        FROM state_city_urls
        WHERE status = 'pending'
    """)

    rows = cursor.fetchall()

    cursor.close()
    connection.close()

    return rows

def update_state_city_status(row_id, status):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE state_city_urls
        SET status = %s
        WHERE id = %s
    """, (status, row_id))

    connection.commit()

    cursor.close()
    connection.close()