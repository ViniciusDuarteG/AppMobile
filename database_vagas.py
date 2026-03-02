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

def create_tables(conn):
    sql_create_vagas_table = """
    CREATE TABLE IF NOT EXISTS vagas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nameVaga TEXT NOT NULL,
    valorDiaria REAL NOT NULL,
    validade);

    """

    try:
        cursor = conn.cursor()
        cursor.execute(sql_create_vagas_table)
        print("Tabela 'vagas' criada")
        conn.commit()
    except Error as e:
        print(f"Erro ao criar tabelas: {e}")

def insert_vaga(conn, nameVaga,valorDiaria, validade, usuarioId):
     
    sql = """ INSERT INTO vagas (nameVaga, valorDiaria, validade, usuario_id) VALUES (?, ?, ?, ?)"""
    
    try:
        cursor = conn.cursor()
        cursor.execute(sql,(nameVaga,valorDiaria, validade,usuarioId))
        conn.commit()
    
    except Error as e:
        print(f"Erro ao adicionar vaga: {e}")

def delete_vaga(conn, vaga_id):
    sql = "DELETE FROM vagas WHERE id = ?"
    try:
        cursor = conn.cursor()
        cursor.execute(sql, (vaga_id,))
        conn.commit()
    except Error as e:
        print("Erro ao excluir vaga:", e)

def initialize_database():
    conn = create_connection(DB_FILE)
    if conn is not None:
        create_tables(conn)
        return conn
    return None

from datetime import date

def select_all_vagas_do_usuario(conn, usuario_id):
    sql = """
        SELECT * FROM vagas
        WHERE usuario_id = ?
    """
    try:
        cursor = conn.cursor()
        cursor.execute(sql, (usuario_id,))
        return cursor.fetchall()
    
    except Error as e:
        print(f"Erro ao buscar vagas: {e}")
        return []

def select_all_vagas(conn):
    sql = """
        SELECT * FROM vagas
    """
    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        return cursor.fetchall()

    except Error as e:
        print(f"Erro ao buscar todas as vagas: {e}")
        return []

if __name__ == '__main__':
    db_conn = initialize_database()

    