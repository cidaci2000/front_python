# main.py
import getpass
from usuario import Usuario
import os
import platform

class SistemaLogin:
    def __init__(self):
        self.usuario = Usuario()
        self.usuario_logado = None
    
    def limpar_tela(self):
        """Limpa a tela do terminal"""
        sistema = platform.system()
        if sistema == 'Windows':
            os.system('cls')
        else:
            os.system('clear')
    
    def mostrar_menu_principal(self):
        """Mostra o menu principal"""
        self.limpar_tela()
        print("=" * 50)
        print("        SISTEMA DE CADASTRO E LOGIN")
        print("=" * 50)
        print("1 - Cadastrar novo usuário")
        print("2 - Login")
        print("3 - Sair")
        print("=" * 50)
    
    def mostrar_menu_usuario(self):
        """Mostra o menu do usuário logado"""
        self.limpar_tela()
        print("=" * 50)
        print(f"        BEM-VINDO, {self.usuario_logado[1].upper()}")
        print("=" * 50)
        print("1 - Alterar senha")
        print("2 - Ver meus dados")
        print("3 - Logout")
        print("=" * 50)
    
    def cadastrar_usuario(self):
        """Cadastra um novo usuário"""
        self.limpar_tela()
        print("=" * 50)
        print("        CADASTRO DE NOVO USUÁRIO")
        print("=" * 50)
        
        nome = input("Nome completo: ").strip()
        email = input("Email: ").strip()
        senha = getpass.getpass("Senha: ")
        confirmar_senha = getpass.getpass("Confirmar senha: ")
        
        if senha != confirmar_senha:
            print("\n❌ As senhas não coincidem!")
            input("\nPressione Enter para continuar...")
            return
        
        sucesso, mensagem = self.usuario.cadastrar(nome, email, senha)
        
        print(f"\n{'✅' if sucesso else '❌'} {mensagem}")
        input("\nPressione Enter para continuar...")
    
    def realizar_login(self):
        """Realiza login do usuário"""
        self.limpar_tela()
        print("=" * 50)
        print("              LOGIN")
        print("=" * 50)
        
        email = input("Email: ").strip()
        senha = getpass.getpass("Senha: ")
        
        sucesso, mensagem = self.usuario.login(email, senha)
        
        if sucesso:
            # Buscar dados do usuário para a sessão
            from database import Database
            db = Database()
            query = "SELECT id, nome, email FROM usuarios WHERE email = %s"
            resultado = db.fetch_one(query, (email,))
            db.close()
            
            if resultado:
                self.usuario_logado = resultado
                print(f"\n✅ {mensagem}")
                input("\nPressione Enter para continuar...")
                self.menu_usuario()
        else:
            print(f"\n❌ {mensagem}")
            input("\nPressione Enter para continuar...")
    
    def alterar_senha(self):
        """Altera a senha do usuário logado"""
        self.limpar_tela()
        print("=" * 50)
        print("              ALTERAR SENHA")
        print("=" * 50)
        
        senha_atual = getpass.getpass("Senha atual: ")
        nova_senha = getpass.getpass("Nova senha: ")
        confirmar_senha = getpass.getpass("Confirmar nova senha: ")
        
        if nova_senha != confirmar_senha:
            print("\n❌ As novas senhas não coincidem!")
            input("\nPressione Enter para continuar...")
            return
        
        sucesso, mensagem = self.usuario.alterar_senha(
            self.usuario_logado[0], senha_atual, nova_senha
        )
        
        print(f"\n{'✅' if sucesso else '❌'} {mensagem}")
        input("\nPressione Enter para continuar...")
    
    def ver_dados_usuario(self):
        """Exibe os dados do usuário logado"""
        self.limpar_tela()
        print("=" * 50)
        print("              MEUS DADOS")
        print("=" * 50)
        print(f"Nome: {self.usuario_logado[1]}")
        print(f"Email: {self.usuario_logado[2]}")
        print("=" * 50)
        input("\nPressione Enter para continuar...")
    
    def menu_usuario(self):
        """Menu do usuário logado"""
        while True:
            self.mostrar_menu_usuario()
            opcao = input("Escolha uma opção: ")
            
            if opcao == '1':
                self.alterar_senha()
            elif opcao == '2':
                self.ver_dados_usuario()
            elif opcao == '3':
                self.usuario_logado = None
                print("\n✅ Logout realizado com sucesso!")
                input("\nPressione Enter para continuar...")
                break
            else:
                print("\n❌ Opção inválida!")
                input("\nPressione Enter para continuar...")
    
    def executar(self):
        """Executa o sistema principal"""
        while True:
            self.mostrar_menu_principal()
            opcao = input("Escolha uma opção: ")
            
            if opcao == '1':
                self.cadastrar_usuario()
            elif opcao == '2':
                self.realizar_login()
            elif opcao == '3':
                print("\n✅ Sistema encerrado!")
                break
            else:
                print("\n❌ Opção inválida!")
                input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    sistema = SistemaLogin()
    sistema.executar()