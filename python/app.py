# app.py
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_from_directory
from database import Database
import bcrypt
import re
import os

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui_123456'
app.config['SESSION_TYPE'] = 'filesystem'

# Rota específica para arquivos estáticos (CSS, JS)
@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

class UsuarioWeb:
    def __init__(self):
        self.db = Database()
    
    def validar_email(self, email):
        padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(padrao, email) is not None
    
    def validar_senha(self, senha):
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
        if not nome or len(nome.strip()) < 3:
            return False, "Nome deve ter pelo menos 3 caracteres"
        
        if not self.validar_email(email):
            return False, "Email inválido"
        
        senha_valida, mensagem = self.validar_senha(senha)
        if not senha_valida:
            return False, mensagem
        
        query = "SELECT id FROM usuarios WHERE email = %s"
        resultado = self.db.fetch_one(query, (email,))
        if resultado:
            return False, "Email já cadastrado"
        
        senha_hash = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt())
        
        query = """
            INSERT INTO usuarios (nome, email, senha, data_cadastro) 
            VALUES (%s, %s, %s, NOW())
        """
        cursor = self.db.execute_query(query, (nome, email, senha_hash))
        
        if cursor:
            return True, "Usuário cadastrado com sucesso!"
        return False, "Erro ao cadastrar usuário"
    
    def login(self, email, senha):
        query = "SELECT id, nome, email, senha, status FROM usuarios WHERE email = %s"
        usuario = self.db.fetch_one(query, (email,))
        
        if not usuario:
            return False, "Email não encontrado", None, None
        
        usuario_id, nome, email, senha_hash, status = usuario
        
        if status == 0:
            return False, "Usuário desativado", None, None
        
        if bcrypt.checkpw(senha.encode('utf-8'), senha_hash.encode('utf-8')):
            query = "UPDATE usuarios SET ultimo_login = NOW() WHERE id = %s"
            self.db.execute_query(query, (usuario_id,))
            return True, f"Bem-vindo, {nome}!", usuario_id, nome
        return False, "Senha incorreta", None, None

usuario_web = UsuarioWeb()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']
        confirmar_senha = request.form['confirmar_senha']
        
        if senha != confirmar_senha:
            flash('As senhas não coincidem!', 'error')
            return redirect(url_for('cadastro'))
        
        sucesso, mensagem = usuario_web.cadastrar(nome, email, senha)
        
        if sucesso:
            flash(mensagem, 'success')
            return redirect(url_for('login'))
        else:
            flash(mensagem, 'error')
            return redirect(url_for('cadastro'))
    
    return render_template('cadastro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        
        sucesso, mensagem, usuario_id, nome = usuario_web.login(email, senha)
        
        if sucesso:
            session['usuario_id'] = usuario_id
            session['usuario_nome'] = nome
            session['usuario_email'] = email
            flash(mensagem, 'success')
            return redirect(url_for('dashboard'))
        else:
            flash(mensagem, 'error')
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'usuario_id' not in session:
        flash('Por favor, faça login primeiro!', 'warning')
        return redirect(url_for('login'))
    
    from datetime import datetime
    return render_template('dashboard.html', 
                         nome=session['usuario_nome'],
                         email=session['usuario_email'],
                         now=datetime.now())

@app.route('/logout')
def logout():
    session.clear()
    flash('Logout realizado com sucesso!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Mostrar caminhos para debug
    print(f"Diretório atual: {os.getcwd()}")
    print(f"Pasta static existe: {os.path.exists('static')}")
    print(f"Pasta css existe: {os.path.exists('static/css')}")
    print(f"Arquivo CSS existe: {os.path.exists('static/css/style.css')}")
    
    app.run(debug=True, port=5000)

@app.route('/teste')
def teste():
    return render_template('test_css.html')

@app.route('/recuperar-senha', methods=['GET', 'POST'])
def recuperar_senha():
    if request.method == 'POST':
        email = request.form['email']
        # Aqui você implementaria o envio de email
        flash('Link de recuperação enviado para o email!', 'success')
        return redirect(url_for('login'))
    return render_template('recuperar_senha.html')