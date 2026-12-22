import customtkinter as ctk

from database.database import validar_login

from views.dashboard import mostrar_dashboard

# Mostra o ecrã de login na janela principal
def mostrar_login(app):
    # Frame principal do login
    frame_login = ctk.CTkFrame(app)

    frame_login.pack(
        padx=200,
        pady=100,
        fill="both",
        expand=True
    )

    # Título da aplicação
    titulo = ctk.CTkLabel(
        frame_login,
        text="LUXURY WHEELS",
        font=("Arial", 32, "bold")
    )

    titulo.pack(pady=(50, 10))

    # Subtítulo do formulário
    subtitulo = ctk.CTkLabel(
        frame_login,
        text="Iniciar sessão",
        font=("Arial", 20)
    )

    subtitulo.pack(pady=(0, 30))

    # Campo para introduzir o username
    entrada_username = ctk.CTkEntry(
        frame_login,
        placeholder_text="Username",
        width=300,
        height=40
    )

    entrada_username.pack(pady=10)

    # Campo para introduzir a password
    entrada_password = ctk.CTkEntry(
        frame_login,
        placeholder_text="Password",
        width=300,
        height=40,
        show="*"
    )

    entrada_password.pack(pady=10)

    # Mensagem utilizada para apresentar erros no login
    mensagem_login = ctk.CTkLabel(
        frame_login,
        text="",
        text_color="red"
    )

    mensagem_login.pack(pady=5)


    # Verifica os dados introduzidos no login
    def fazer_login():
        username = entrada_username.get()
        password = entrada_password.get()

        utilizador = validar_login(username, password)

        if utilizador:
            # Remove o ecrã de login
            frame_login.destroy()

            # Abre o dashboard e permite regressar ao login
            mostrar_dashboard(
                app,
                utilizador,
                mostrar_login
            )
        else:
            mensagem_login.configure(
                text="Username ou password incorretos."
            )


    # Botão de login
    botao_entrar = ctk.CTkButton(
        frame_login,
        text="Entrar",
        command=fazer_login
    )

    botao_entrar.pack(pady=20)


