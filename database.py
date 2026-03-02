import sqlite3
from sqlite3 import Error
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "dados_app.db")

#Criação da conexão
def create_connection(db_file):
    """Cria a conexão com o banco de dados. Se o arquivo não existe, ele é criado."""
    conn = None
    try:
        # Se 'dados_app.db' não existir, o sqlite3.connect() o cria.
        conn = sqlite3.connect(db_file)
        print(f"Banco de dados '{db_file}' conectado/criado com sucesso.")
        
    except Error as e:
        print(f"Erro ao conectar/criar o banco de dados: {e}") #Retorno somente via terminal 
    return conn

def initialize_database():
    """Função que será chamada pelo app.py para iniciar a conexão."""
    conn = create_connection(DB_FILE)
    print("Debug conn:", conn)
    return conn

def insert_usuarios(conn, nome, email, senha, numero):
    sql = """INSERT INTO usuarios (nome, email, password, numero)
    VALUES (?,?,?,?)"""
    try:
        cursor = conn.cursor()
        cursor.execute(sql,(nome,email,senha,numero))
        conn.commit()
        return True
    
    except sqlite3.IntegrityError:
        return False

    except Exception as e:
        print("Erro ao inserir usuário:", e)
        return False

def buscar_creditos(conn, usuario_id):
    SQL = "SELECT creditos FROM usuarios WHERE id = ?"
    cursor = conn.cursor()
    cursor.execute(SQL,(usuario_id,))
    resultado = cursor.fetchone()

    if resultado:
        return resultado[0]
    return 0

def adicionar_creditos(conn, usuario_id, qtd):
    sql = "UPDATE usuarios SET creditos = creditos + ? WHERE id = ?"
    cursor = conn.cursor()
    cursor.execute(sql,(qtd, usuario_id))
    conn.commit()

def gastar_creditos(conn, usuario_id,qtd):
    sql = """
    UPDATE usuarios SET creditos = creditos - ?
    WHERE id = ? AND creditos = ?"""

    cursor = conn.cursor()
    cursor.execute(sql(qtd,usuario_id,qtd))
    conn.commit()

    return cursor.rowcount == 1 

