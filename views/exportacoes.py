import customtkinter as ctk
from tkinter import messagebox

from utilitarios.exportacao import exportar_dados


def mostrar_exportacoes(frame_conteudo):

    # Limpa o conteúdo atual
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    titulo = ctk.CTkLabel(
        frame_conteudo,
        text="Exportar Dados",
        font=("Arial", 28, "bold")
    )

    titulo.pack(
        pady=(30, 20)
    )

    frame_exportacao = ctk.CTkFrame(
        frame_conteudo
    )

    frame_exportacao.pack(
        padx=30,
        pady=20
    )

    # Dados a exportar
    label_dados = ctk.CTkLabel(
        frame_exportacao,
        text="Dados a exportar:"
    )

    label_dados.grid(
        row=0,
        column=0,
        padx=20,
        pady=20,
        sticky="w"
    )

    combo_dados = ctk.CTkComboBox(
        frame_exportacao,
        values=[
            "Veículos",
            "Clientes",
            "Reservas",
            "Formas de pagamento"
        ],
        width=250
    )

    combo_dados.grid(
        row=0,
        column=1,
        padx=20,
        pady=20
    )

    combo_dados.set("Clientes")

    # Formato
    label_formato = ctk.CTkLabel(
        frame_exportacao,
        text="Formato:"
    )

    label_formato.grid(
        row=1,
        column=0,
        padx=20,
        pady=20,
        sticky="w"
    )

    combo_formato = ctk.CTkComboBox(
        frame_exportacao,
        values=[
            "Excel (.xlsx)",
            "CSV (.csv)"
        ],
        width=250
    )

    combo_formato.grid(
        row=1,
        column=1,
        padx=20,
        pady=20
    )

    combo_formato.set("Excel (.xlsx)")

    botao_exportar = ctk.CTkButton(
        frame_exportacao,
        text="Exportar",
        width=200,
        command=lambda: realizar_exportacao(
            combo_dados,
            combo_formato
        )
    )

    botao_exportar.grid(
        row=2,
        column=0,
        columnspan=2,
        padx=20,
        pady=(10, 25)
    )



def realizar_exportacao(combo_dados, combo_formato):

    tabelas = {
        "Veículos": "veiculos",
        "Clientes": "clientes",
        "Reservas": "reservas",
        "Formas de pagamento": "formas_pagamento"
    }

    formatos = {
        "Excel (.xlsx)": "excel",
        "CSV (.csv)": "csv"
    }

    tabela = tabelas.get(
        combo_dados.get()
    )

    formato = formatos.get(
        combo_formato.get()
    )

    caminho = exportar_dados(
        tabela,
        formato
    )

    if caminho:
        messagebox.showinfo(
            "Exportação concluída",
            f"Ficheiro exportado com sucesso:\n\n{caminho}"
        )
    else:
        messagebox.showerror(
            "Erro",
            "Não foi possível exportar os dados."
        )



