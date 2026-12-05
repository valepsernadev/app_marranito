import sqlite3

DB_PATH = 'datos.db'

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def inicializar_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movimientos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            valor REAL NOT NULL,
            categoria TEXT NOT NULL,
            tipo TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def guardar_movimiento(fecha, descripcion, valor, categoria, tipo):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO movimientos (fecha, descripcion, valor, categoria, tipo)
        VALUES (?, ?, ?, ?, ?)
    ''', (fecha, descripcion, valor, categoria, tipo))
    conn.commit()
    conn.close()

def obtener_movimientos():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM movimientos ORDER BY fecha DESC')
    movimientos = cursor.fetchall()
    conn.close()
    return movimientos
