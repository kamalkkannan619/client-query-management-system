import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",   # replace with your MySQL root password
    database="client_query_db"
)

cursor = conn.cursor()

# Insert sample query
cursor.execute("""
    INSERT INTO queries (client_name, query_text, status)
    VALUES (%s, %s, %s)
""", ("Kamal", "Need project details", "Pending"))

conn.commit()

print("Query inserted successfully!")

# Fetch queries
cursor.execute("SELECT * FROM queries")
for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()
