import sqlite3
from sqlite3 import Error

DB_FILE= "dados_app.db"

#Criação da conexão
def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Conexão com o banco concluida com sucesso!")
    
    except Error as e:
        print("Erro ao conectar/criar o banco de dados:", e )
    return conn

def select_candidatos_por_vaga(conn, vaga_id):
    sql = """
        SELECT 
            u.id,
            u.nome,
            u.numero,
            c.data_candidatura
        FROM candidaturas c
        JOIN usuarios u ON u.id = c.usuario_id
        WHERE c.vaga_id = ?
        ORDER BY c.data_candidatura DESC
    """
    cursor = conn.cursor()
    cursor.execute(sql, (vaga_id,))
    return cursor.fetchall()

def insert_candidatura(conn, usuario_id, vaga_id):
    sql = """
        INSERT INTO candidaturas (usuario_id, vaga_id, data_candidatura)
        VALUES (?, ?, DATE('now'))
    """
    try:
        cursor = conn.cursor()
        cursor.execute(sql, (usuario_id, vaga_id))
        conn.commit()
        return True
    except Error as e:
        print(f"Erro ao inserir candidatura: {e}")
        return False

def usuario_ja_candidatado(conn, usuario_id, vaga_id):
    sql = """
        SELECT 1 FROM candidaturas
        WHERE usuario_id = ? AND vaga_id = ?
    """
    cursor = conn.cursor()
    cursor.execute(sql, (usuario_id, vaga_id))
    return cursor.fetchone() is not None
