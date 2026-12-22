import customtkinter as ctk

import sqlite3

from database.database import (
    listar_clientes,
    adicionar_cliente,
    atualizar_cliente,
    eliminar_cliente
)

from datetime import datetime

import re

from tkinter import messagebox

#Valida NIF
def nif_valido(nif):
    return len(nif) == 9 and nif.isdigit()

#Valida telefone
def telefone_valido(telefone):
    return len(telefone) == 9 and telefone.isdigit()

#Valida email
def email_valido(email):
    padrao = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    return re.fullmatch(
        padrao,
        email
    ) is not None

def guardar_cliente(
    entrada_nome,
    entrada_nif,
    entrada_email,
    entrada_telefone,
    entrada_morada,
    mensagem_erro,
    janela_adicionar,
    frame_conteudo
):
    # Recolhe os dados do formulário
    nome = entrada_nome.get().strip()
    nif = entrada_nif.get().strip()
    email = entrada_email.get().strip().lower()
    telefone = entrada_telefone.get().strip()
    morada = entrada_morada.get().strip()

    # Verifica campos vazios
    if (
        not nome
        or not nif
        or not email
        or not telefone
        or not morada
    ):
        mensagem_erro.configure(
            text="Preencha todos os campos."
        )
        return

    #Validar NIF
    if not nif_valido(nif):
        mensagem_erro.configure(
            text="O NIF deve ter 9 números."
        )
        return

    # Validar o telefone
    if not telefone_valido(telefone):
        mensagem_erro.configure(
            text="O telefone deve ter 9 números."
        )
        return

    # Validar o email
    if not email_valido(email):
        mensagem_erro.configure(
            text="Introduza um email válido."
        )
        return

    # Data de registo automática
    data_registo = datetime.now().strftime(
        "%Y-%m-%d"
    )

    #Adiciona o cliente a base de dados
    try:
        adicionar_cliente(
            nome,
            nif,
            email,
            telefone,
            morada,
            data_registo
        )

    except sqlite3.IntegrityError:
        mensagem_erro.configure(
            text="Já existe um cliente com esse NIF ou email."
        )
        return

    janela_adicionar.destroy()
    mostrar_clientes(frame_conteudo)


def guardar_alteracoes_cliente(
    cliente,
    entrada_nome,
    entrada_nif,
    entrada_email,
    entrada_telefone,
    entrada_morada,
    mensagem_erro,
    janela_editar,
    frame_conteudo
):
    nome = entrada_nome.get().strip()
    nif = entrada_nif.get().strip()
    email = entrada_email.get().strip().lower()
    telefone = entrada_telefone.get().strip()
    morada = entrada_morada.get().strip()

    # Verifica campos vazios
    if (
        not nome
        or not nif
        or not email
        or not telefone
        or not morada
    ):
        mensagem_erro.configure(
            text="Preencha todos os campos."
        )
        return

    # Valida o NIF
    if not nif_valido(nif):
        mensagem_erro.configure(
            text="O NIF deve ter 9 números."
        )
        return

    # Valida o telefone
    if not telefone_valido(telefone):
        mensagem_erro.configure(
            text="O telefone deve ter 9 números."
        )
        return

    # Valida o email
    if not email_valido(email):
        mensagem_erro.configure(
            text="Introduza um email válido."
        )
        return

    #Atualiza o cliente na base de dados
    try:
        atualizar_cliente(
            cliente[0],
            nome,
            nif,
            email,
            telefone,
            morada
        )

    except sqlite3.IntegrityError:
        mensagem_erro.configure(
            text="Já existe um cliente com esse NIF ou email."
        )
        return

    janela_editar.destroy()
    mostrar_clientes(frame_conteudo)


def abrir_formulario_adicionar(frame_conteudo):

    janela_adicionar = ctk.CTkToplevel()
    janela_adicionar.title("Adicionar Cliente")
    janela_adicionar.geometry("500x550")

    janela_adicionar.transient()
    janela_adicionar.grab_set()
    janela_adicionar.focus_force()

    titulo = ctk.CTkLabel(
        janela_adicionar,
        text="Adicionar Cliente",
        font=ctk.CTkFont(
            size=24,
            weight="bold"
        )
    )

    titulo.pack(
        pady=(25, 20)
    )

    label_nome = ctk.CTkLabel(
        janela_adicionar,
        text="Nome"
    )
    label_nome.pack()

    entrada_nome = ctk.CTkEntry(
        janela_adicionar,
        width=350
    )
    entrada_nome.pack(pady=(0, 8))

    label_nif = ctk.CTkLabel(
        janela_adicionar,
        text="NIF"
    )
    label_nif.pack()

    entrada_nif = ctk.CTkEntry(
        janela_adicionar,
        width=350
    )
    entrada_nif.pack(pady=(0, 8))

    label_email = ctk.CTkLabel(
        janela_adicionar,
        text="Email"
    )
    label_email.pack()

    entrada_email = ctk.CTkEntry(
        janela_adicionar,
        width=350
    )
    entrada_email.pack(pady=(0, 8))

    label_telefone = ctk.CTkLabel(
        janela_adicionar,
        text="Telefone"
    )
    label_telefone.pack()

    entrada_telefone = ctk.CTkEntry(
        janela_adicionar,
        width=350
    )
    entrada_telefone.pack(pady=(0, 8))

    label_morada = ctk.CTkLabel(
        janela_adicionar,
        text="Morada"
    )
    label_morada.pack()

    entrada_morada = ctk.CTkEntry(
        janela_adicionar,
        width=350
    )
    entrada_morada.pack(pady=(0, 8))

    mensagem_erro = ctk.CTkLabel(
        janela_adicionar,
        text=""
    )
    mensagem_erro.pack(pady=10)

    botao_guardar = ctk.CTkButton(
        janela_adicionar,
        text="Guardar",
        command=lambda: guardar_cliente(
            entrada_nome,
            entrada_nif,
            entrada_email,
            entrada_telefone,
            entrada_morada,
            mensagem_erro,
            janela_adicionar,
            frame_conteudo
        )
    )

    botao_guardar.pack(pady=15)


def abrir_formulario_editar(
    frame_conteudo,
    cliente
):
    janela_editar = ctk.CTkToplevel()
    janela_editar.title("Editar Cliente")
    janela_editar.geometry("500x550")

    janela_editar.transient()
    janela_editar.grab_set()
    janela_editar.focus_force()

    titulo = ctk.CTkLabel(
        janela_editar,
        text="Editar Cliente",
        font=ctk.CTkFont(
            size=24,
            weight="bold"
        )
    )

    titulo.pack(
        pady=(25, 20)
    )

    label_nome = ctk.CTkLabel(
        janela_editar,
        text="Nome"
    )
    label_nome.pack()

    entrada_nome = ctk.CTkEntry(
        janela_editar,
        width=350
    )
    entrada_nome.pack(pady=(0, 8))
    entrada_nome.insert(0, cliente[1])

    label_nif = ctk.CTkLabel(
        janela_editar,
        text="NIF"
    )
    label_nif.pack()

    entrada_nif = ctk.CTkEntry(
        janela_editar,
        width=350
    )
    entrada_nif.pack(pady=(0, 8))
    entrada_nif.insert(0, cliente[2])

    label_email = ctk.CTkLabel(
        janela_editar,
        text="Email"
    )
    label_email.pack()

    entrada_email = ctk.CTkEntry(
        janela_editar,
        width=350
    )
    entrada_email.pack(pady=(0, 8))
    entrada_email.insert(0, cliente[3])

    label_telefone = ctk.CTkLabel(
        janela_editar,
        text="Telefone"
    )
    label_telefone.pack()

    entrada_telefone = ctk.CTkEntry(
        janela_editar,
        width=350
    )
    entrada_telefone.pack(pady=(0, 8))
    entrada_telefone.insert(0, cliente[4])

    label_morada = ctk.CTkLabel(
        janela_editar,
        text="Morada"
    )
    label_morada.pack()

    entrada_morada = ctk.CTkEntry(
        janela_editar,
        width=350
    )
    entrada_morada.pack(pady=(0, 8))
    entrada_morada.insert(0, cliente[5])

    mensagem_erro = ctk.CTkLabel(
        janela_editar,
        text=""
    )
    mensagem_erro.pack(pady=10)

    botao_guardar = ctk.CTkButton(
        janela_editar,
        text="Guardar Alterações",
        command=lambda: guardar_alteracoes_cliente(
            cliente,
            entrada_nome,
            entrada_nif,
            entrada_email,
            entrada_telefone,
            entrada_morada,
            mensagem_erro,
            janela_editar,
            frame_conteudo
        )
    )

    botao_guardar.pack(pady=15)


def confirmar_eliminar_cliente(
    frame_conteudo,
    cliente
):
    #Caixa de confirmação de eliminar
    confirmar = messagebox.askyesno(
        "Eliminar Cliente",
        f"Tem a certeza que pretende eliminar {cliente[1]}?"
    )

    if not confirmar:
        return

    try:
        eliminar_cliente(
            cliente[0]
        )

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Erro",
            "Este cliente não pode ser eliminado porque tem reservas associadas."
        )
        return

    mostrar_clientes(frame_conteudo)


def mostrar_clientes(frame_conteudo):

    # Limpa o conteúdo atual
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    titulo = ctk.CTkLabel(
        frame_conteudo,
        text="Clientes",
        font=ctk.CTkFont(
            size=26,
            weight="bold"
        )
    )

    titulo.pack(
        pady=(20, 10)
    )

    botao_adicionar = ctk.CTkButton(
        frame_conteudo,
        text="+ Adicionar Cliente",
        command=lambda: abrir_formulario_adicionar(
            frame_conteudo
        )
    )

    botao_adicionar.pack(
        pady=(0, 10)
    )

    frame_lista = ctk.CTkScrollableFrame(
        frame_conteudo
    )

    frame_lista.pack(
        padx=20,
        pady=10,
        fill="both",
        expand=True
    )

    cabecalhos = [
        "Nome",
        "NIF",
        "Email",
        "Telefone",
        "Morada",
        "Data de Registo",
        "Ações"
    ]

    # Cria os cabeçalhos da tabela
    for coluna, texto in enumerate(cabecalhos):
        label = ctk.CTkLabel(
            frame_lista,
            text=texto,
            font=ctk.CTkFont(
                weight="bold"
            )
        )

        label.grid(
            row=0,
            column=coluna,
            padx=10,
            pady=10,
            sticky="w"
        )

    # Vai buscar os clientes à base de dados
    clientes = listar_clientes()

    # Mostra os clientes
    for linha, cliente in enumerate(
            clientes,
            start=1
    ):
        dados = [
            cliente[1],  # Nome
            cliente[2],  # NIF
            cliente[3],  # Email
            cliente[4],  # Telefone
            cliente[5],  # Morada
            cliente[6]  # Data de registo
        ]

        # Mostra os dados do cliente
        for coluna, valor in enumerate(dados):
            label = ctk.CTkLabel(
                frame_lista,
                text=str(valor)
            )

            label.grid(
                row=linha,
                column=coluna,
                padx=10,
                pady=8,
                sticky="w"
            )

        # Cria uma zona para os botões de ações
        frame_acoes = ctk.CTkFrame(
            frame_lista,
            fg_color="transparent"
        )

        frame_acoes.grid(
            row=linha,
            column=6,
            padx=10,
            pady=8
        )

        # Botão Editar
        botao_editar = ctk.CTkButton(
            frame_acoes,
            text="Editar",
            width=70,
            command=lambda c=cliente: abrir_formulario_editar(
                frame_conteudo,
                c
            )
        )

        botao_editar.pack(
            side="left",
            padx=(0, 5)
        )

        # Botão Eliminar
        botao_eliminar = ctk.CTkButton(
            frame_acoes,
            text="Eliminar",
            width=70,
            command=lambda c=cliente: confirmar_eliminar_cliente(
                frame_conteudo,
                c
            )
        )

        botao_eliminar.pack(
            side="left"
        )















