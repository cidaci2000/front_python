# diagnose.py
import mysql.connector
from mysql.connector import Error

def diagnosticar():
    print("=" * 50)
    print("DIAGNÓSTICO DO BANCO DE DADOS")
    print("=" * 50)
    
    try:
        # Conectar sem especificar banco
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''
        )
        
        cursor = conn.cursor()
        
        # Listar todos os bancos
        cursor.execute("SHOW DATABASES")
        bancos = cursor.fetchall()
        
        print("\n📁 Bancos de dados disponíveis:")
        for banco in bancos:
            print(f"  - {banco[0]}")
        
        # Verificar se o banco 'python' existe
        if ('python',) in bancos:
            print("\n✅ Banco 'python' encontrado!")
            
            # Usar o banco python
            cursor.execute("USE python")
            
            # Listar tabelas
            cursor.execute("SHOW TABLES")
            tabelas = cursor.fetchall()
            
            if tabelas:
                print("\n📋 Tabelas no banco 'python':")
                for tabela in tabelas:
                    print(f"  - {tabela[0]}")
            else:
                print("\n⚠️ Nenhuma tabela encontrada no banco 'python'")
                print("   Execute o script SQL para criar as tabelas.")
        else:
            print("\n❌ Banco 'python' não encontrado!")
            print("   Execute: CREATE DATABASE python;")
        
        cursor.close()
        conn.close()
        
    except Error as e:
        print(f"\n❌ Erro: {e}")

if __name__ == "__main__":
    diagnosticar()