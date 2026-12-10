import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="ai_chatbot"
    )

try:
    conn = get_connection()
    print("MySQL Connected Successfully!")
    conn.close()

except Exception as e:
    print("Connection Failed:", e)