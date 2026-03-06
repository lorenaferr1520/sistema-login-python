import customtkinter as ctk

# configuração aparência
ctk.set_appearance_mode('light')

# criação das funções de funcionalidades
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()
    
    # verificar se o usuario é Lorena e a senha 123456
    if not usuario or not senha:
        resultado_login.configure(text='Preencha todos os campos!', text_color='orange')
    elif usuario == 'Lorena' and senha == '123456':
        resultado_login.configure(text='Login feito com sucesso!',text_color='green')
    else:
        resultado_login.configure(text='Login incorreto!',text_color ='red')

# criação da janela principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')

# criação dos campos
# Label
label_usuario = ctk.CTkLabel(app,text='Usuário')
label_usuario.pack(pady=10)
# Entry
campo_usuario = ctk.CTkEntry(app,placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=10)
# Label
label_senha = ctk.CTkLabel(app,text='Senha')
label_senha.pack(pady=10)
# Entry
campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua senha',show='*')
campo_senha.pack(pady=10)
# Button
botao_login = ctk.CTkButton(app,text='Login',command=validar_login)
botao_login.pack(pady=10)
# campo feedback de login
resultado_login = ctk.CTkLabel(app,text='')
resultado_login.pack(pady=10)

# iniciar a aplicação
app.mainloop()