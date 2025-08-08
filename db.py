import sqlite3

def init_db():
    conn = sqlite3.connect('kyc.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            extracted_info TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_user(name, info):
    conn = sqlite3.connect('kyc.db')
    c = conn.cursor()
    c.execute('INSERT INTO users (name, extracted_info) VALUES (?, ?)', (name, info))
    conn.commit()
    conn.close()