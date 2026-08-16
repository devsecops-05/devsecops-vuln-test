
import os
import sqlite3

API_KEY = "sk-1234567890abcdef1234567890abcdef"

def get_user(username):
    import sqlite3

def run_command(username):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchone()
    os.system("ping " + user_input)
