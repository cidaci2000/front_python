# test_db.py
from database import Database
from config import Config

def testar_conexao():
    """Testa a conexão com o banco de dados"""
    print("=" * 50)
    print("TESTE DE CONEXÃO COM BANCO DE DADOS")
    print("=" * 50)
    
    print(f"\nConfigurações:")
    print(f"Host: {Config.DB_HOST}")
    print(f"Usuário: {Config.DB_USER}")
    print(f"Senha: {'*' * len(Config.DB_PASSWORD)}")
    print(f"Banco: {Config.DB_NAME}")
    
    try:
        db = Database()
        
        if db.connection and db.connection.is_connected():
            print("\n✅ Conexão estabelecida com sucesso!")
            
            # Testar uma query simples (sem commit)
            cursor = db.connection.cursor()
            cursor.execute("SELECT VERSION()")
            resultado = cursor.fetchone()
            cursor.close()
            
            if resultado:
                print(f"✅ Versão do MySQL: {resultado[0]}")
            
            # Verificar se a tabela usuarios existe
            query = """
                SELECT COUNT(*) FROM information_schema.tables 
                WHERE table_schema = %s AND table_name = 'usuarios'
            """
            cursor = db.connection.cursor()
            cursor.execute(query, (Config.DB_NAME,))
            resultado = cursor.fetchone()
            cursor.close()
            
            if resultado and resultado[0] > 0:
                print("✅ Tabela 'usuarios' encontrada!")
                
                # Contar usuários existentes
                cursor = db.connection.cursor()
                cursor.execute("SELECT COUNT(*) FROM usuarios")
                total = cursor.fetchone()
                cursor.close()
                print(f"📊 Total de usuários cadastrados: {total[0]}")
            else:
                print("❌ Tabela 'usuarios' não encontrada!")
                print("\n📝 Para criar as tabelas, execute no MySQL:")
                print("""
CREATE DATABASE IF NOT EXISTS python;
USE python;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultimo_login TIMESTAMP NULL,
    status TINYINT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS logs_acesso (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT,
    data_acesso TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tipo_acesso VARCHAR(50),
    ip_address VARCHAR(45),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);
                """)
            
            db.close()
            return True
        else:
            print("\n❌ Falha na conexão com o banco de dados!")
            print("\nVerifique:")
            print("1. Se o MySQL/XAMPP está rodando")
            print("2. Se as credenciais estão corretas no config.py")
            print("3. Se o banco de dados 'python' existe")
            return False
            
    except Exception as e:
        print(f"\n❌ Erro durante o teste: {e}")
        print(traceback.format_exc())
        return False

if __name__ == "__main__":
    import traceback
    testar_conexao()