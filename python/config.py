# config.py
class Config:
    # Configurações do banco de dados
    DB_HOST = 'localhost'  # ou '127.0.0.1'
    DB_USER = 'root'  # seu usuário do MySQL
    DB_PASSWORD = ''  # sua senha (deixe vazio se não tiver senha)
    DB_NAME = 'python'  # nome do banco que você está usando
    
    # Configurações de segurança
    SECRET_KEY = 'sua_chave_secreta_aqui_123456'
    SALT_ROUNDS = 12
    
    # Configurações do sistema
    MAX_LOGIN_ATTEMPTS = 3
    LOCKOUT_TIME = 300