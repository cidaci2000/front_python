# database.py
import mysql.connector
from mysql.connector import Error
from config import Config
import traceback

class Database:
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        """Estabelece conexão com o banco de dados"""
        try:
            self.connection = mysql.connector.connect(
                host=Config.DB_HOST,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME,
                autocommit=True,  # Ativar autocommit para evitar problemas
                use_pure=True  # Usar implementação pura em Python
            )
            print("✅ Conexão com banco de dados estabelecida!")
            return True
        except Error as e:
            print(f"❌ Erro ao conectar ao MySQL: {e}")
            print(f"Detalhes: {traceback.format_exc()}")
            return False
    
    def close(self):
        """Fecha a conexão com o banco de dados"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("🔌 Conexão com banco de dados fechada")
    
    def execute_query(self, query, params=None, commit=True):
        """Executa uma query SQL"""
        cursor = None
        try:
            if not self.connection or not self.connection.is_connected():
                print("⚠️ Conexão perdida, tentando reconectar...")
                self.connect()
            
            cursor = self.connection.cursor()
            
            # Executar a query
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            # Só fazer commit se for uma query de modificação (INSERT, UPDATE, DELETE)
            if commit and query.strip().upper().startswith(('INSERT', 'UPDATE', 'DELETE', 'CREATE', 'ALTER', 'DROP')):
                self.connection.commit()
            
            return cursor
        except Error as e:
            print(f"❌ Erro ao executar query: {e}")
            print(f"Query: {query}")
            print(f"Parâmetros: {params}")
            if commit and query.strip().upper().startswith(('INSERT', 'UPDATE', 'DELETE')):
                if self.connection:
                    self.connection.rollback()
            return None
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
            print(traceback.format_exc())
            return None
    
    def fetch_one(self, query, params=None):
        """Retorna um único registro"""
        cursor = None
        try:
            cursor = self.execute_query(query, params, commit=False)
            if cursor:
                result = cursor.fetchone()
                return result
            return None
        except Exception as e:
            print(f"❌ Erro no fetch_one: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
    
    def fetch_all(self, query, params=None):
        """Retorna todos os registros"""
        cursor = None
        try:
            cursor = self.execute_query(query, params, commit=False)
            if cursor:
                result = cursor.fetchall()
                return result
            return None
        except Exception as e:
            print(f"❌ Erro no fetch_all: {e}")
            return None
        finally:
            if cursor:
                cursor.close()