// static/js/script.js
document.addEventListener('DOMContentLoaded', function() {
    // Auto-fechar alerts após 5 segundos
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateX(-20px)';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
    
    // Validação de senha em tempo real
    const senhaInput = document.getElementById('senha');
    if (senhaInput) {
        senhaInput.addEventListener('input', function() {
            const senha = this.value;
            const temMaiuscula = /[A-Z]/.test(senha);
            const temMinuscula = /[a-z]/.test(senha);
            const temNumero = /[0-9]/.test(senha);
            const tamanhoOk = senha.length >= 8;
            
            let mensagem = '';
            let cor = 'green';
            
            if (senha.length > 0) {
                if (!tamanhoOk) mensagem += '❌ Mínimo 8 caracteres<br>';
                if (!temMaiuscula) mensagem += '❌ 1 letra maiúscula<br>';
                if (!temMinuscula) mensagem += '❌ 1 letra minúscula<br>';
                if (!temNumero) mensagem += '❌ 1 número<br>';
                
                if (tamanhoOk && temMaiuscula && temMinuscula && temNumero) {
                    mensagem = '✅ Senha forte!';
                    cor = 'green';
                } else {
                    cor = 'red';
                }
            }
            
            const small = this.parentElement.querySelector('small');
            if (small) {
                small.innerHTML = mensagem;
                small.style.color = cor;
            }
        });
    }
    
    // Validação de email em tempo real
    const emailInput = document.getElementById('email');
    if (emailInput) {
        emailInput.addEventListener('input', function() {
            const email = this.value;
            const regex = /^[^\s@]+@([^\s@]+\.)+[^\s@]+$/;
            const isValid = regex.test(email);
            
            if (email.length > 0) {
                if (isValid) {
                    this.style.borderColor = 'green';
                } else {
                    this.style.borderColor = 'red';
                }
            } else {
                this.style.borderColor = '#e0e0e0';
            }
        });
    }
    
    // Confirmação de senha
    const confirmarSenha = document.getElementById('confirmar_senha');
    if (confirmarSenha && senhaInput) {
        confirmarSenha.addEventListener('input', function() {
            if (this.value !== senhaInput.value) {
                this.style.borderColor = 'red';
                if (!this.parentElement.querySelector('.error-message')) {
                    const errorMsg = document.createElement('small');
                    errorMsg.className = 'error-message';
                    errorMsg.style.color = 'red';
                    errorMsg.innerHTML = '❌ As senhas não coincidem';
                    this.parentElement.appendChild(errorMsg);
                }
            } else {
                this.style.borderColor = 'green';
                const errorMsg = this.parentElement.querySelector('.error-message');
                if (errorMsg) errorMsg.remove();
            }
        });
    }
    
    // Adicionar efeito de loading nos botões
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                const originalText = submitBtn.innerHTML;
                submitBtn.innerHTML = '<span class="loading"></span> Processando...';
                submitBtn.disabled = true;
                
                setTimeout(() => {
                    submitBtn.innerHTML = originalText;
                    submitBtn.disabled = false;
                }, 3000);
            }
        });
    });
    
    // Efeito de hover nos cards do dashboard
    const infoCards = document.querySelectorAll('.info-card');
    infoCards.forEach(card => {
        card.addEventListener('click', function() {
            const titulo = this.querySelector('h3').innerText;
            console.log(`Clicou no card: ${titulo}`);
            // Aqui você pode adicionar ações específicas
        });
    });
    
    // Mostrar/esconder senha
    const addPasswordToggle = () => {
        const passwordFields = document.querySelectorAll('input[type="password"]');
        passwordFields.forEach(field => {
            const wrapper = document.createElement('div');
            wrapper.style.position = 'relative';
            field.parentNode.insertBefore(wrapper, field);
            wrapper.appendChild(field);
            
            const toggle = document.createElement('span');
            toggle.innerHTML = '👁️';
            toggle.style.position = 'absolute';
            toggle.style.right = '10px';
            toggle.style.top = '50%';
            toggle.style.transform = 'translateY(-50%)';
            toggle.style.cursor = 'pointer';
            toggle.style.opacity = '0.6';
            
            toggle.addEventListener('click', function() {
                const type = field.getAttribute('type') === 'password' ? 'text' : 'password';
                field.setAttribute('type', type);
                this.innerHTML = type === 'password' ? '👁️' : '🙈';
            });
            
            wrapper.appendChild(toggle);
        });
    };
    
    addPasswordToggle();
});