import customtkinter as ctk

from database.database import (
    listar_reservas,
    listar_clientes,
    listar_veiculos,
    listar_formas_pagamento,
    adicionar_reserva,
    atualizar_reserva,
    eliminar_reserva,
    cancelar_reserva
)

from tkinter import messagebox

from datetime import datetime


def cancelar_reserva_interface(
    frame_conteudo,
    id_reserva
):
    confirmacao = messagebox.askyesno(
        "Confirmar cancelamento",
        "Tem a certeza que pretende cancelar esta reserva?"
    )

    if not confirmacao:
        return

    cancelar_reserva(
        id_reserva
    )

    messagebox.showinfo(
        "Sucesso",
        "Reserva cancelada com sucesso."
    )

    mostrar_reservas(
        frame_conteudo
    )


def apagar_reserva(
    frame_conteudo,
    id_reserva
):
    confirmacao = messagebox.askyesno(
        "Confirmar eliminação",
        "Tem a certeza que pretende eliminar esta reserva?"
    )

    if not confirmacao:
        return

    eliminar_reserva(
        id_reserva
    )

    messagebox.showinfo(
        "Sucesso",
        "Reserva eliminada com sucesso."
    )

    mostrar_reservas(
        frame_conteudo
    )

def guardar_reserva(
    frame_conteudo,
    janela_adicionar,
    combo_cliente,
    combo_veiculo,
    entrada_data_inicio,
    entrada_data_fim,
    combo_pagamento,
    clientes,
    veiculos,
    formas_pagamento
):
    cliente_selecionado = combo_cliente.get()
    veiculo_selecionado = combo_veiculo.get()
    pagamento_selecionado = combo_pagamento.get()

    data_inicio = entrada_data_inicio.get().strip()
    data_fim = entrada_data_fim.get().strip()

    # Verifica se todos os campos estão preenchidos
    if (
        not cliente_selecionado
        or not veiculo_selecionado
        or not pagamento_selecionado
        or not data_inicio
        or not data_fim
    ):
        messagebox.showerror(
            "Erro",
            "Preencha todos os campos."
        )
        return

    # Valida as datas introduzidas
    try:
        inicio = datetime.strptime(
            data_inicio,
            "%Y-%m-%d"
        )

        fim = datetime.strptime(
            data_fim,
            "%Y-%m-%d"
        )

    except ValueError:
        messagebox.showerror(
            "Erro",
            "As datas devem estar no formato AAAA-MM-DD."
        )
        return

    if fim <= inicio:
        messagebox.showerror(
            "Erro",
            "A data de fim deve ser posterior à data de início."
        )
        return

    # Obtém o ID do cliente selecionado
    id_cliente = next(
        cliente[0]
        for cliente in clientes
        if f"{cliente[1]} - {cliente[2]}" == cliente_selecionado
    )

    # Obtém o ID do veículo selecionado
    id_veiculo = next(
        veiculo[0]
        for veiculo in veiculos
        if f"{veiculo[2]} {veiculo[3]} - {veiculo[1]}" == veiculo_selecionado
    )

    # Obtém o ID da forma de pagamento selecionada
    id_pagamento = next(
        pagamento[0]
        for pagamento in formas_pagamento
        if pagamento[1] == pagamento_selecionado
    )

    # Adiciona a reserva à base de dados
    valor_total = adicionar_reserva(
        id_cliente,
        id_veiculo,
        id_pagamento,
        data_inicio,
        data_fim
    )

    # Verifica se a reserva foi criada
    if valor_total is None:
        messagebox.showerror(
            "Erro",
            "Não foi possível criar a reserva. "
            "Verifique a disponibilidade do veículo."
        )
        return

    messagebox.showinfo(
        "Sucesso",
        f"Reserva criada com sucesso.\n"
        f"Valor total: {valor_total:.2f} €"
    )

    janela_adicionar.destroy()

    mostrar_reservas(
        frame_conteudo
    )

def guardar_edicao_reserva(
    frame_conteudo,
    janela_editar,
    id_reserva,
    combo_cliente,
    combo_veiculo,
    entrada_data_inicio,
    entrada_data_fim,
    combo_pagamento,
    combo_estado,
    clientes,
    veiculos,
    formas_pagamento
):
    # Recolhe os dados do formulário
    cliente_selecionado = combo_cliente.get()
    veiculo_selecionado = combo_veiculo.get()
    pagamento_selecionado = combo_pagamento.get()
    estado = combo_estado.get()

    data_inicio = entrada_data_inicio.get().strip()
    data_fim = entrada_data_fim.get().strip()

    # Verifica se todos os campos estão preenchidos
    if (
        not cliente_selecionado
        or not veiculo_selecionado
        or not pagamento_selecionado
        or not estado
        or not data_inicio
        or not data_fim
    ):
        messagebox.showerror(
            "Erro",
            "Preencha todos os campos."
        )
        return

    # Valida as datas
    try:
        inicio = datetime.strptime(
            data_inicio,
            "%Y-%m-%d"
        )

        fim = datetime.strptime(
            data_fim,
            "%Y-%m-%d"
        )

    except ValueError:
        messagebox.showerror(
            "Erro",
            "As datas devem estar no formato AAAA-MM-DD."
        )
        return

    if fim <= inicio:
        messagebox.showerror(
            "Erro",
            "A data de fim deve ser posterior à data de início."
        )
        return

    # Obtém o ID do cliente selecionado
    id_cliente = next(
        cliente[0]
        for cliente in clientes
        if f"{cliente[1]} - {cliente[2]}" == cliente_selecionado
    )

    # Obtém o ID do veículo selecionado
    id_veiculo = next(
        veiculo[0]
        for veiculo in veiculos
        if f"{veiculo[2]} {veiculo[3]} - {veiculo[1]}" == veiculo_selecionado
    )

    # Obtém o ID da forma de pagamento
    id_pagamento = next(
        pagamento[0]
        for pagamento in formas_pagamento
        if pagamento[1] == pagamento_selecionado
    )

    # Atualiza a reserva na base de dados
    valor_total = atualizar_reserva(
        id_reserva,
        id_cliente,
        id_veiculo,
        id_pagamento,
        data_inicio,
        data_fim,
        estado
    )

    # Verifica se foi possível atualizar
    if valor_total is None:
        messagebox.showerror(
            "Erro",
            "Não foi possível atualizar a reserva. "
            "Verifique a disponibilidade do veículo."
        )
        return

    messagebox.showinfo(
        "Sucesso",
        f"Reserva atualizada com sucesso.\n"
        f"Valor total: {valor_total:.2f} €"
    )

    janela_editar.destroy()

    mostrar_reservas(
        frame_conteudo
    )



def abrir_formulario_editar(
    frame_conteudo,
    reserva
):
    # Avisa se a reserva estiver cancelada
    if reserva[8] == "Cancelada":
        confirmacao = messagebox.askyesno(
            "Reserva cancelada",
            "Está a editar uma reserva cancelada.\n"
            "Tem a certeza que pretende continuar?"
        )

        if not confirmacao:
            return

    janela_editar = ctk.CTkToplevel()
    janela_editar.title("Editar Reserva")
    janela_editar.geometry("500x650")

    janela_editar.transient()
    janela_editar.grab_set()
    janela_editar.focus_force()

    titulo = ctk.CTkLabel(
        janela_editar,
        text="Editar Reserva",
        font=ctk.CTkFont(
            size=24,
            weight="bold"
        )
    )

    titulo.pack(
        pady=(25, 20)
    )

    # Obtém os dados necessários
    clientes = listar_clientes()
    veiculos = listar_veiculos()
    formas_pagamento = listar_formas_pagamento()

    nomes_clientes = [
        f"{cliente[1]} - {cliente[2]}"
        for cliente in clientes
    ]

    label_cliente = ctk.CTkLabel(
        janela_editar,
        text="Cliente"
    )
    label_cliente.pack()

    combo_cliente = ctk.CTkComboBox(
        janela_editar,
        values=nomes_clientes,
        width=350
    )

    combo_cliente.pack(
        pady=(0, 10)
    )

    # Seleciona o cliente atual da reserva
    for cliente in clientes:
        if cliente[0] == reserva[10]:
            combo_cliente.set(
                f"{cliente[1]} - {cliente[2]}"
            )
            break

    nomes_veiculos = [
        f"{veiculo[2]} {veiculo[3]} - {veiculo[1]}"
        for veiculo in veiculos
    ]

    label_veiculo = ctk.CTkLabel(
        janela_editar,
        text="Veículo"
    )
    label_veiculo.pack()

    combo_veiculo = ctk.CTkComboBox(
        janela_editar,
        values=nomes_veiculos,
        width=350
    )

    combo_veiculo.pack(
        pady=(0, 10)
    )

    # Seleciona o veículo atual da reserva
    for veiculo in veiculos:
        if veiculo[0] == reserva[11]:
            combo_veiculo.set(
                f"{veiculo[2]} {veiculo[3]} - {veiculo[1]}"
            )
            break

    nomes_pagamentos = [
        pagamento[1]
        for pagamento in formas_pagamento
    ]

    label_pagamento = ctk.CTkLabel(
        janela_editar,
        text="Forma de Pagamento"
    )
    label_pagamento.pack()

    combo_pagamento = ctk.CTkComboBox(
        janela_editar,
        values=nomes_pagamentos,
        width=350
    )

    combo_pagamento.pack(
        pady=(0, 10)
    )

    # Seleciona a forma de pagamento atual
    for pagamento in formas_pagamento:
        if pagamento[0] == reserva[12]:
            combo_pagamento.set(
                pagamento[1]
            )
            break

    # Data de início
    label_data_inicio = ctk.CTkLabel(
        janela_editar,
        text="Data de início"
    )
    label_data_inicio.pack()

    entrada_data_inicio = ctk.CTkEntry(
        janela_editar,
        width=350
    )

    entrada_data_inicio.pack(
        pady=(0, 10)
    )

    entrada_data_inicio.insert(
        0,
        reserva[5]
    )

    # Data de fim
    label_data_fim = ctk.CTkLabel(
        janela_editar,
        text="Data de fim"
    )
    label_data_fim.pack()

    entrada_data_fim = ctk.CTkEntry(
        janela_editar,
        width=350
    )

    entrada_data_fim.pack(
        pady=(0, 10)
    )

    entrada_data_fim.insert(
        0,
        reserva[6]
    )

    # Estados possíveis da reserva
    estados = [
        "Ativa",
        "Concluída",
        "Cancelada"
    ]

    # Estado da reserva
    label_estado = ctk.CTkLabel(
        janela_editar,
        text="Estado"
    )
    label_estado.pack()

    combo_estado = ctk.CTkComboBox(
        janela_editar,
        values=estados,
        width=350
    )

    combo_estado.pack(
        pady=(0, 10)
    )

    combo_estado.set(
        reserva[8]
    )

    botao_guardar = ctk.CTkButton(
        janela_editar,
        text="Guardar Alterações",
        command=lambda: guardar_edicao_reserva(
            frame_conteudo,
            janela_editar,
            reserva[0],
            combo_cliente,
            combo_veiculo,
            entrada_data_inicio,
            entrada_data_fim,
            combo_pagamento,
            combo_estado,
            clientes,
            veiculos,
            formas_pagamento
        )
    )

    botao_guardar.pack(
        pady=20
    )


def abrir_formulario_adicionar(frame_conteudo):

    janela_adicionar = ctk.CTkToplevel()
    janela_adicionar.title("Adicionar Reserva")
    janela_adicionar.geometry("500x600")

    janela_adicionar.transient()
    janela_adicionar.grab_set()
    janela_adicionar.focus_force()

    titulo = ctk.CTkLabel(
        janela_adicionar,
        text="Adicionar Reserva",
        font=ctk.CTkFont(
            size=24,
            weight="bold"
        )
    )

    titulo.pack(
        pady=(25, 20)
    )

    # Obtém os clientes da base de dados
    clientes = listar_clientes()

    nomes_clientes = [
        f"{cliente[1]} - {cliente[2]}"
        for cliente in clientes
    ]

    label_cliente = ctk.CTkLabel(
        janela_adicionar,
        text="Cliente"
    )
    label_cliente.pack()

    combo_cliente = ctk.CTkComboBox(
        janela_adicionar,
        values=nomes_clientes,
        width=350
    )

    combo_cliente.pack(
        pady=(0, 10)
    )

    # Obtém os veículos da base de dados
    veiculos = listar_veiculos()

    nomes_veiculos = [
        f"{veiculo[2]} {veiculo[3]} - {veiculo[1]}"
        for veiculo in veiculos
    ]

    label_veiculo = ctk.CTkLabel(
        janela_adicionar,
        text="Veículo"
    )
    label_veiculo.pack()

    combo_veiculo = ctk.CTkComboBox(
        janela_adicionar,
        values=nomes_veiculos,
        width=350
    )

    combo_veiculo.pack(
        pady=(0, 10)
    )

    label_data_inicio = ctk.CTkLabel(
        janela_adicionar,
        text="Data de início"
    )
    label_data_inicio.pack()

    entrada_data_inicio = ctk.CTkEntry(
        janela_adicionar,
        placeholder_text="AAAA-MM-DD",
        width=350
    )

    entrada_data_inicio.pack(
        pady=(0, 10)
    )

    label_data_fim = ctk.CTkLabel(
        janela_adicionar,
        text="Data de fim"
    )
    label_data_fim.pack()

    entrada_data_fim = ctk.CTkEntry(
        janela_adicionar,
        placeholder_text="AAAA-MM-DD",
        width=350
    )

    entrada_data_fim.pack(
        pady=(0, 10)
    )

    # Obtém as formas de pagamento
    formas_pagamento = listar_formas_pagamento()

    nomes_pagamentos = [
        pagamento[1]
        for pagamento in formas_pagamento
    ]

    label_pagamento = ctk.CTkLabel(
        janela_adicionar,
        text="Forma de Pagamento"
    )
    label_pagamento.pack()

    combo_pagamento = ctk.CTkComboBox(
        janela_adicionar,
        values=nomes_pagamentos,
        width=350
    )

    combo_pagamento.pack(
        pady=(0, 10)
    )

    botao_guardar = ctk.CTkButton(
        janela_adicionar,
        text="Guardar Reserva",
        command=lambda: guardar_reserva(
            frame_conteudo,
            janela_adicionar,
            combo_cliente,
            combo_veiculo,
            entrada_data_inicio,
            entrada_data_fim,
            combo_pagamento,
            clientes,
            veiculos,
            formas_pagamento
        )
    )

    botao_guardar.pack(
        pady=20
    )


def mostrar_reservas(frame_conteudo):

    # Limpa o conteúdo atual
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    titulo = ctk.CTkLabel(
        frame_conteudo,
        text="Reservas",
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
        text="+ Adicionar Reserva",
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
        "Cliente",
        "Veículo",
        "Pagamento",
        "Início",
        "Fim",
        "Valor",
        "Estado",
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

    # Vai buscar as reservas à base de dados
    reservas = listar_reservas()

    # Mostra as reservas
    for linha, reserva in enumerate(
        reservas,
        start=1
    ):
        veiculo = (
            f"{reserva[2]} {reserva[3]}"
        )

        dados = [
            reserva[1],              # Cliente
            veiculo,                 # Veículo
            reserva[4],              # Pagamento
            reserva[5],              # Data de início
            reserva[6],              # Data de fim
            f"{reserva[7]:.2f} €",   # Valor total
            reserva[8]               # Estado
        ]

        # Mostra os dados da reserva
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

        # Frame para os botões de ação
        frame_acoes = ctk.CTkFrame(
            frame_lista,
            fg_color="transparent"
        )

        frame_acoes.grid(
            row=linha,
            column=7,
            padx=5,
            pady=8
        )

        # Botão Editar
        botao_editar = ctk.CTkButton(
            frame_acoes,
            text="Editar",
            width=70,
            command=lambda r=reserva: abrir_formulario_editar(
                frame_conteudo,
                r
            )
        )

        botao_editar.pack(
            side="left",
            padx=3
        )

        # Botão Cancelar
        botao_cancelar = ctk.CTkButton(
            frame_acoes,
            text="Cancelar",
            width=70,
            command=lambda r=reserva: cancelar_reserva_interface(
                frame_conteudo,
                r[0]
            )
        )

        # Desativa o botão se a reserva já estiver cancelada
        if reserva[8] == "Cancelada":
            botao_cancelar.configure(
                state="disabled"
            )

        botao_cancelar.pack(
            side="left",
            padx=3
        )

        # Botão Eliminar
        botao_eliminar = ctk.CTkButton(
            frame_acoes,
            text="Eliminar",
            width=70,
            command=lambda r=reserva: apagar_reserva(
                frame_conteudo,
                r[0]
            )
        )

        botao_eliminar.pack(
            side="left",
            padx=3
        )










