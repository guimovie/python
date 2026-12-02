import customtkinter as ctk
import time

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')

class Aplicativo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Sistema de cadastro de clientes')
        self.geometry('900x500')

        # Configuração da tela
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Parte Lateral
        self.barra_lateral = ctk.CTkFrame(self, width=200)
        self.barra_lateral.grid(row=0, column=0, sticky='nsew')
        
        # Parte Principal
        self.janela_abas = ctk.CTkTabview(self, width=400)
        self.janela_abas.grid(row=0, column=1, sticky='nsew', padx=10)
        self.janela_abas.add('Perfil')
        self.janela_abas.add('Preferências')
        self.janela_abas.add('Sistema')

        self.contruir_abalateral()   
        self.contruir_abaperfil()   
        self.contruir_abapreferencias()   
        self.contruir_abasistema()   

    def contruir_abalateral(self):
        self.titulo = ctk.CTkLabel(self.barra_lateral, text='Meu App', font=ctk.CTkFont(size=24, weight='bold'))
        self.titulo.pack(pady=(30, 10), padx=10)

        self.subtitulo = ctk.CTkLabel(self.barra_lateral, text='')
        self.subtitulo.pack(pady=(0, 10))

        self.botao_principal = ctk.CTkButton(self.barra_lateral, text='Dashboard Principal', command=self.ir_para_sistema)
        self.botao_principal.pack(pady=30, padx=10)

        self.switch_mode = ctk.CTkSwitch(self.barra_lateral, text='Tema Dark', command=self.mudar_tema)
        self.switch_mode.pack(pady=10, side='bottom')
        self.switch_mode.select()

    def contruir_abaperfil(self):
        self.aba_perfil = self.janela_abas.tab('Perfil')

        self.campo_nome = ctk.CTkEntry(self.aba_perfil, placeholder_text='Digite seu nome: ', width=300)
        self.campo_nome.pack(pady=20)

        self.nivel_usuario = ctk.IntVar(value=0)
        self.radio_label = ctk.CTkLabel(self.aba_perfil, text='Nível Usuário: ')
        self.radio_label.pack(pady=5)

        self.radio_usuario = ctk.CTkRadioButton(self.aba_perfil,text='Básico', 
                                                variable=self.nivel_usuario, value=1)
        self.radio_usuario.pack(pady=5)

        self.radio_admin = ctk.CTkRadioButton(self.aba_perfil,text='Admin', 
                                              variable=self.nivel_usuario, value=2)
        self.radio_admin.pack(pady=5)

        self.checkbox_notificacao = ctk.CTkCheckBox(self.aba_perfil, text='Receber Notificações')
        self.checkbox_notificacao.pack(pady=20)

        self.botao_salvar = ctk.CTkButton(self.aba_perfil, text='Salvar Perfil', command=self.salvar_perfil)
        self.botao_salvar.pack(pady=10)
    
    def contruir_abapreferencias(self):
        self.aba_preferencias = self.janela_abas.tab('Preferências')

        self.idiomas_label = ctk.CTkLabel(self.aba_preferencias, text='Selecione o idioma: ')
        self.idiomas_label.pack(pady=(20, 10))

        self.idiomas_menu = ctk.CTkOptionMenu(self.aba_preferencias, values=['Português', 'Inglês', 'Espanhol'])
        self.idiomas_menu.pack()

        self.volume_label = ctk.CTkLabel(self.aba_preferencias, text='Volume do Sistema')
        self.volume_label.pack(pady=(20, 10))

        self.volume_slider = ctk.CTkSlider(self.aba_preferencias, from_=0, to=100, command=self.atualizar_volume)
        self.volume_slider.pack()
        self.volume_slider.set(50)

        self.volume_valor_label = ctk.CTkLabel(self.aba_preferencias, text='50%')
        self.volume_valor_label.pack()
    
    def contruir_abasistema(self):
        self.aba_sistema = self.janela_abas.tab('Sistema')

        self.progresso_label = ctk.CTkLabel(self.aba_sistema, text='Testar Carregamento do Sistema', 
                                            font=ctk.CTkFont(family='Arial', size=14))
        self.progresso_label.pack(pady=20)

        self.progresso_barra = ctk.CTkProgressBar(self.aba_sistema, width=400)
        self.progresso_barra.pack(pady=10)
        self.progresso_barra.set(0)

        self.progresso_botao = ctk.CTkButton(self.aba_sistema, text='Iniciar teste', command=self.carregar)
        self.progresso_botao.pack(pady=10)

        self.texto_concluido = ctk.CTkLabel(self.aba_sistema, text='')
        self.texto_concluido.pack(pady=10)

    def ir_para_sistema(self):
        self.janela_abas.set('Sistema')

    def mudar_tema(self):
        if self.switch_mode.get() == 1:
            ctk.set_appearance_mode('dark')
            ctk.set_default_color_theme('blue')
        else: 
            ctk.set_appearance_mode('light')
            ctk.set_default_color_theme('dark-blue')

    def salvar_perfil(self):
        usuario = self.campo_nome.get()
        if usuario == '' or usuario is None:
            usuario = 'Meu'

        if self.nivel_usuario.get() == 0:
            nivel = 'Não definido'
        elif self.nivel_usuario.get() == 1:
            nivel = 'Usuário'
        else:
            nivel = 'Administrador'

        notificacoes = self.checkbox_notificacao.get()

        self.titulo.configure(text=f'{usuario} App')
        self.subtitulo.configure(text=nivel)

    def atualizar_volume(self, volume_novo_valor):
        self.volume_valor_label.configure(text=f'{int(volume_novo_valor)}%')

    def carregar(self):
        for i in range(100):
            time.sleep(0.01)
            self.progresso_barra.set((i + 1) / 100)
            self.update()

        self.texto_concluido.configure(text='Teste concluído!')
    
janela = Aplicativo()
janela.mainloop()
