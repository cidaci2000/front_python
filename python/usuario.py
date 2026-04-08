# usuario.py
import bcrypt
from datetime import datetime
from database import Database
import re
import traceback

class Usuario:
    def __init__(self):
        try:
            self.db = Database()
            if not self.db.connection or not self.db.connection.is_connected():
                print("❌ Não foi possível conectar ao banco de dados")
        except Exception as e:
            print(f"❌ Erro ao inicializar Usuario: {e}")
            raise
    
    def validar_email(self, email):
        """Valida o formato do email"""
        if not email:
            return False
        padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(padrao, email) is not None
    
    def validar_senha(self, senha):
        """Valida a força da senha"""
        if not senha:
            return False, "Senha não pode estar vazia"
        
        if len(senha) < 8:
            return False, "A senha deve ter no mínimo 8 caracteres"
        if not re.search(r'[A-Z]', senha):
            return False, "A senha deve conter pelo menos uma letra maiúscula"
        if not re.search(r'[a-z]', senha):
            return False, "A senha deve conter pelo menos uma letra minúscula"
        if not re.search(r'[0-9]', senha):
            return False, "A senha deve conter pelo menos um número"
        return True, "Senha válida"
    
    def cadastrar(self, nome, email, senha):
        """Cadastra um novo usuário"""
        try:
            print("\n🔧 Iniciando cadastro...")
            
            # Validar dados
            if not nome or len(nome.strip()) < 3:
                return False, "Nome deve ter pelo menos 3 caracteres"
            
            if not self.validar_email(email):
                return False, f"Email inválido: {email}"
            
            senha_valida, mensagem = self.validar_senha(senha)
            if not senha_valida:
                return False, mensagem
            
            print("✅ Validações passadas")
            
            # Verificar se email já existe
            query = "SELECT id FROM usuarios WHERE email = %s"
            print(f"Verificando email: {email}")
            resultado = self.db.fetch_one(query, (email,))
            
            if resultado:
                return False, f"Email {email} já cadastrado"
            
            print("✅ Email disponível")
            
            # Hash da senha
            print("Gerando hash da senha...")
            salt = bcrypt.gensalt()
            senha_hash = bcrypt.hashpw(senha.encode('utf-8'), salt)
            print(f"Hash gerado: {senha_hash[:20]}...")
            
            # Inserir usuário
            query = """
                INSERT INTO usuarios (nome, email, senha, data_cadastro) 
                VALUES (%s, %s, %s, NOW())
            """
            params = (nome, email, senha_hash)
            print(f"Inserindo usuário: nome={nome}, email={email}")
            
            cursor = self.db.execute_query(query, params)
            
            if cursor:
                usuario_id = cursor.lastrowid
                print(f"✅ Usuário inserido com ID: {usuario_id}")
                return True, "Usuário cadastrado com sucesso!"
            else:
                print("❌ Erro: cursor retornou None")
                return False, "Erro ao cadastrar usuário - falha na execução da query"
                
        except bcrypt.Error as e:
            print(f"❌ Erro no bcrypt: {e}")
            return False, f"Erro na criptografia da senha: {str(e)}"
        except Exception as e:
            print(f"❌ Erro inesperado no cadastro: {e}")
            print(traceback.format_exc())
            return False, f"Erro ao cadastrar: {str(e)}"
    
    def login(self, email, senha):
        """Realiza login do usuário"""
        try:
            # Buscar usuário pelo email
            query = "SELECT id, nome, email, senha, status FROM usuarios WHERE email = %s"
            usuario = self.db.fetch_one(query, (email,))
            
            if not usuario:
                return False, "Email não encontrado"
            
            usuario_id, nome, email, senha_hash, status = usuario
            
            # Verificar status
            if status == 0:
                return False, "Usuário desativado. Contate o administrador."
            
            # Verificar senha
            if bcrypt.checkpw(senha.encode('utf-8'), senha_hash.encode('utf-8')):
                # Atualizar último login
                query = "UPDATE usuarios SET ultimo_login = NOW() WHERE id = %s"
                self.db.execute_query(query, (usuario_id,))
                
                # Registrar log
                self.registrar_log(usuario_id, 'login_sucesso')
                
                return True, f"Login realizado com sucesso! Bem-vindo, {nome}!"
            
            # Registrar tentativa de login falha
            self.registrar_log(usuario_id, 'login_falha')
            return False, "Senha incorreta"
            
        except Exception as e:
            print(f"❌ Erro no login: {e}")
            return False, f"Erro ao realizar login: {str(e)}"
    
    def registrar_log(self, usuario_id, tipo_acesso):
        """Registra logs de acesso"""
        try:
            query = """
                INSERT INTO logs_acesso (usuario_id, tipo_acesso, data_acesso) 
                VALUES (%s, %s, NOW())
            """
            self.db.execute_query(query, (usuario_id, tipo_acesso))
        except Exception as e:
            print(f"⚠️ Erro ao registrar log: {e}")
    
    def listar_usuarios(self):
        """Lista todos os usuários (para administração)"""
        try:
            query = "SELECT id, nome, email, data_cadastro, ultimo_login, status FROM usuarios"
            return self.db.fetch_all(query)
        except Exception as e:
            print(f"❌ Erro ao listar usuários: {e}")
            return []
    
    def alterar_status(self, usuario_id, status):
        """Altera status do usuário (ativar/desativar)"""
        try:
            query = "UPDATE usuarios SET status = %s WHERE id = %s"
            cursor = self.db.execute_query(query, (status, usuario_id))
            return cursor is not None
        except Exception as e:
            print(f"❌ Erro ao alterar status: {e}")
            return False
    
    def alterar_senha(self, usuario_id, senha_atual, nova_senha):
        """Altera a senha do usuário"""
        try:
            # Buscar senha atual
            query = "SELECT senha FROM usuarios WHERE id = %s"
            resultado = self.db.fetch_one(query, (usuario_id,))
            
            if not resultado:
                return False, "Usuário não encontrado"
            
            senha_hash = resultado[0]
            
            # Verificar senha atual
            if not bcrypt.checkpw(senha_atual.encode('utf-8'), senha_hash.encode('utf-8')):
                return False, "Senha atual incorreta"
            
            # Validar nova senha
            senha_valida, mensagem = self.validar_senha(nova_senha)
            if not senha_valida:
                return False, mensagem
            
            # Hash da nova senha
            nova_senha_hash = bcrypt.hashpw(nova_senha.encode('utf-8'), bcrypt.gensalt())
            
            # Atualizar senha
            query = "UPDATE usuarios SET senha = %s WHERE id = %s"
            cursor = self.db.execute_query(query, (nova_senha_hash, usuario_id))
            
            if cursor:
                return True, "Senha alterada com sucesso!"
            return False, "Erro ao alterar senha"
            
        except Exception as e:
            print(f"❌ Erro ao alterar senha: {e}")
            return False, f"Erro: {str(e)}"
    
    def __del__(self):
        """Fecha conexão com o banco ao destruir o objeto"""
        if hasattr(self, 'db'):
            self.db.close()

