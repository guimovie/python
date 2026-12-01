import customtkinter as ctk

ctk.set_appearance_mode('dark')

def validar_cadastro():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    if usuario == 'adm' and senha == '123':
        resultado_login.configure(text='Login feito com sucesso', text_color='green')
    else:
        resultado_login.configure(text='Login incorreto', text_color='red')


app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')

# Texto de usuário
label_usuario = ctk.CTkLabel(app, text='Usuário')
label_usuario.pack(pady=10)

# Campo de usuário
campo_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu usuário:')
campo_usuario.pack(pady=5)

# Texto de senha
label_senha = ctk.CTkLabel(app, text='Senha')
label_senha.pack(pady=10)

# Campo de senha
campo_senha = ctk.CTkEntry(app, placeholder_text='Digite sua senha:', show='*')
campo_senha.pack(pady=5)

# Botão de login
botao_login = ctk.CTkButton(app, text='Login', command=validar_cadastro)
botao_login.pack(pady=10)

# Texto de confirmação
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)

app.mainloop()