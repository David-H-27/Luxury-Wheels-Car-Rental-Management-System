import customtkinter as ctk
from tkinter import messagebox

from database.database import (
    listar_formas_pagamento,
    adicionar_forma_pagamento,
    atualizar_forma_pagamento,
    eliminar_forma_pagamento
)

def mostrar_pagamentos(frame_conteudo):

    # Limpa o conteúdo atual
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    # Título
    titulo = ctk.CTkLabel(
        frame_conteudo,
        text="Formas de Pagamento",
        font=("Arial", 28, "bold")
    )

    titulo.pack(
        pady=(30, 20)
    )

    # Botão para adicionar
    botao_adicionar = ctk.CTkButton(
        frame_conteudo,
        text="+ Adicionar Forma de Pagamento",
        command=lambda: abrir_formulario_adicionar(
            frame_conteudo
        )
    )

    botao_adicionar.pack(
        pady=(0, 20)
    )

    # Frame da lista
    frame_lista = ctk.CTkScrollableFrame(
        frame_conteudo
    )

    frame_lista.pack(
        padx=20,
        pady=10,
        fill="both",
        expand=True
    )

    # Cabeçalhos
    label_descricao = ctk.CTkLabel(
        frame_lista,
        text="Descrição",
        font=("Arial", 14, "bold")
    )

    label_descricao.grid(
        row=0,
        column=0,
        padx=20,
        pady=10
    )

    label_acoes = ctk.CTkLabel(
        frame_lista,
        text="Ações",
        font=("Arial", 14, "bold")
    )

    label_acoes.grid(
        row=0,
        column=1,
        padx=20,
        pady=10
    )

    # Obtém as formas de pagamento da base de dados
    formas_pagamento = listar_formas_pagamento()

    for linha, pagamento in enumerate(
        formas_pagamento,
        start=1
    ):
        descricao = ctk.CTkLabel(
            frame_lista,
            text=pagamento[1]
        )

        descricao.grid(
            row=linha,
            column=0,
            padx=20,
            pady=8
        )

        frame_acoes = ctk.CTkFrame(
            frame_lista,
            fg_color="transparent"
        )

        frame_acoes.grid(
            row=linha,
            column=1,
            padx=20,
            pady=8
        )

        # Botao editar
        botao_editar = ctk.CTkButton(
            frame_acoes,
            text="Editar",
            width=70,
            command=lambda p=pagamento: abrir_formulario_editar(
                frame_conteudo,
                p
            )
        )

        botao_editar.pack(
            side="left",
            padx=3
        )

        # Botão eliminar
        botao_eliminar = ctk.CTkButton(
            frame_acoes,
            text="Eliminar",
            width=70,
            command=lambda p=pagamento: apagar_pagamento(
                frame_conteudo,
                p[0]
            )
        )

        botao_eliminar.pack(
            side="left",
            padx=3
        )



def abrir_formulario_editar(
    frame_conteudo,
    pagamento
):
    janela_editar = ctk.CTkToplevel()
    janela_editar.title("Editar Forma de Pagamento")
    janela_editar.geometry("400x250")

    janela_editar.transient()
    janela_editar.grab_set()
    janela_editar.focus_force()

    label_descricao = ctk.CTkLabel(
        janela_editar,
        text="Descrição"
    )

    label_descricao.pack(
        pady=(30, 5)
    )

    entrada_descricao = ctk.CTkEntry(
        janela_editar,
        width=250
    )

    entrada_descricao.pack(
        pady=5
    )

    # Apresenta a descrição atual
    entrada_descricao.insert(
        0,
        pagamento[1]
    )

    botao_guardar = ctk.CTkButton(
        janela_editar,
        text="Guardar Alterações",
        command=lambda: guardar_edicao_pagamento(
            frame_conteudo,
            janela_editar,
            pagamento[0],
            entrada_descricao
        )
    )

    botao_guardar.pack(
        pady=25
    )


def abrir_formulario_adicionar(frame_conteudo):

    janela_adicionar = ctk.CTkToplevel()
    janela_adicionar.title("Adicionar Forma de Pagamento")
    janela_adicionar.geometry("400x250")

    janela_adicionar.transient()
    janela_adicionar.grab_set()
    janela_adicionar.focus_force()

    label_descricao = ctk.CTkLabel(
        janela_adicionar,
        text="Descrição"
    )

    label_descricao.pack(
        pady=(30, 5)
    )

    entrada_descricao = ctk.CTkEntry(
        janela_adicionar,
        width=250
    )

    entrada_descricao.pack(
        pady=5
    )

    botao_guardar = ctk.CTkButton(
        janela_adicionar,
        text="Guardar",
        command=lambda: guardar_pagamento(
            frame_conteudo,
            janela_adicionar,
            entrada_descricao
        )
    )

    botao_guardar.pack(
        pady=25
    )


def apagar_pagamento(
    frame_conteudo,
    id_pagamento
):
    confirmacao = messagebox.askyesno(
        "Confirmar eliminação",
        "Tem a certeza que pretende eliminar esta forma de pagamento?"
    )

    if not confirmacao:
        return

    try:
        eliminar_forma_pagamento(
            id_pagamento
        )

    except Exception:
        messagebox.showerror(
            "Erro",
            "Esta forma de pagamento não pode ser eliminada "
            "porque está associada a uma reserva."
        )
        return

    messagebox.showinfo(
        "Sucesso",
        "Forma de pagamento eliminada com sucesso."
    )

    mostrar_pagamentos(
        frame_conteudo
    )


def guardar_edicao_pagamento(
    frame_conteudo,
    janela_editar,
    id_pagamento,
    entrada_descricao
):
    descricao = entrada_descricao.get().strip()

    if not descricao:
        messagebox.showerror(
            "Erro",
            "Introduza uma descrição."
        )
        return

    try:
        atualizar_forma_pagamento(
            id_pagamento,
            descricao
        )

    except Exception:
        messagebox.showerror(
            "Erro",
            "Não foi possível atualizar a forma de pagamento. "
            "Verifique se a descrição já existe."
        )
        return

    messagebox.showinfo(
        "Sucesso",
        "Forma de pagamento atualizada com sucesso."
    )

    janela_editar.destroy()

    mostrar_pagamentos(
        frame_conteudo
    )


def guardar_pagamento(
    frame_conteudo,
    janela_adicionar,
    entrada_descricao
):
    descricao = entrada_descricao.get().strip()

    if not descricao:
        messagebox.showerror(
            "Erro",
            "Introduza uma descrição."
        )
        return

    try:
        adicionar_forma_pagamento(
            descricao
        )

    except Exception:
        messagebox.showerror(
            "Erro",
            "Não foi possível adicionar a forma de pagamento. "
            "Verifique se já existe."
        )
        return

    messagebox.showinfo(
        "Sucesso",
        "Forma de pagamento adicionada com sucesso."
    )

    janela_adicionar.destroy()

    mostrar_pagamentos(
        frame_conteudo
    )




