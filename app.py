import streamlit as st
import mysql.connector

# Page title
st.title("Client Query Management System")

# Input form
client_name = st.text_input("Client Name")
query_text = st.text_area("Query")

if st.button("Submit Query"):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",   # replace with your MySQL root password
        database="client_query_db"
    )
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO queries (client_name, query_text, status)
        VALUES (%s, %s, %s)
    """, (client_name, query_text, "Pending"))
    conn.commit()
    cursor.close()
    conn.close()
    st.success("Query submitted successfully!")

# Display queries
if st.button("View All Queries"):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="client_query_db"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM queries")
    rows = cursor.fetchall()
    for row in rows:
        st.write(row)
    cursor.close()
    conn.close()
