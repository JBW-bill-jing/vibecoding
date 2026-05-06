import mysql.connector
from mysql.connector import Error

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ch02_insureco"
    )
except Error as e:
    print(f"Connection failed: {e}")
    exit(1)

cursor = conn.cursor()
cursor.execute("SELECT * FROM customer")
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]

print(" | ".join(columns))
print("-" * (len(columns) * 15))
for row in rows:
    print(" | ".join(str(val) for val in row))

print(f"\n{len(rows)} record(s) found.")

cursor.close()
conn.close()
