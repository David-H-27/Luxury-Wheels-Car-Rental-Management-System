import customtkinter as ctk

from views.login import mostrar_login


# Configuração do aspeto da aplicação
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Cria a janela principal
app = ctk.CTk()

app.title("Luxury Wheels")
app.geometry("1000x650")

mostrar_login(app)

# Mantém a aplicação aberta
app.mainloop()