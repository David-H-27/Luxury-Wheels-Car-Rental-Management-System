import customtkinter as ctk

from views.veiculos import mostrar_veiculos

from views.clientes import mostrar_clientes

from views.reservas import mostrar_reservas

from views.pagamentos import mostrar_pagamentos

from views.exportacoes import mostrar_exportacoes

from database.database import (
    contar_veiculos_disponiveis,
    contar_clientes,
    contar_reservas_ativas,
    calcular_faturacao_mensal,
    listar_revisoes_proximas
)

from datetime import datetime


def mostrar_inicio(frame_conteudo, utilizador):

    # Limpa o conteúdo atual
    for widget in frame_conteudo.winfo_children():
        widget.destroy()

    # Obtém os dados da base de dados
    veiculos_disponiveis = contar_veiculos_disponiveis()
    total_clientes = contar_clientes()
    reservas_ativas = contar_reservas_ativas()
    revisoes_proximas = listar_revisoes_proximas()

    # Título
    titulo = ctk.CTkLabel(
        frame_conteudo,
        text="Dashboard",
        font=("Arial", 32, "bold")
    )

    titulo.pack(
        pady=(30, 5)
    )

    # Mensagem de boas-vindas
    mensagem = ctk.CTkLabel(
        frame_conteudo,
        text=f"Bem-vindo, {utilizador[1]}!",
        font=("Arial", 18)
    )

    mensagem.pack(
        pady=(0, 25)
    )

    # Frame dos indicadores
    frame_indicadores = ctk.CTkFrame(
        frame_conteudo,
        fg_color="transparent"
    )

    frame_indicadores.pack(
        padx=20,
        pady=10,
        fill="x"
    )

    # Cartão dos veículos disponíveis
    card_veiculos = ctk.CTkFrame(
        frame_indicadores
    )

    card_veiculos.grid(
        row=0,
        column=0,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    label_veiculos = ctk.CTkLabel(
        card_veiculos,
        text="Veículos disponíveis",
        font=("Arial", 16, "bold")
    )

    label_veiculos.pack(
        pady=(20, 5),
        padx=30
    )

    valor_veiculos = ctk.CTkLabel(
        card_veiculos,
        text=str(veiculos_disponiveis),
        font=("Arial", 28, "bold")
    )

    valor_veiculos.pack(
        pady=(5, 20)
    )

    # Cartão dos clientes
    card_clientes = ctk.CTkFrame(
        frame_indicadores
    )

    card_clientes.grid(
        row=0,
        column=1,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    label_clientes = ctk.CTkLabel(
        card_clientes,
        text="Clientes registados",
        font=("Arial", 16, "bold")
    )

    label_clientes.pack(
        pady=(20, 5),
        padx=30
    )

    valor_clientes = ctk.CTkLabel(
        card_clientes,
        text=str(total_clientes),
        font=("Arial", 28, "bold")
    )

    valor_clientes.pack(
        pady=(5, 20)
    )

    # Cartão das reservas ativas
    card_reservas = ctk.CTkFrame(
        frame_indicadores
    )

    card_reservas.grid(
        row=0,
        column=2,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    label_reservas = ctk.CTkLabel(
        card_reservas,
        text="Reservas ativas",
        font=("Arial", 16, "bold")
    )

    label_reservas.pack(
        pady=(20, 5),
        padx=30
    )

    valor_reservas = ctk.CTkLabel(
        card_reservas,
        text=str(reservas_ativas),
        font=("Arial", 28, "bold")
    )

    valor_reservas.pack(
        pady=(5, 20)
    )

    # Faz os três cartões ocuparem o mesmo espaço
    frame_indicadores.grid_columnconfigure(
        (0, 1, 2),
        weight=1
    )

    # Cartão da faturação mensal
    card_faturacao = ctk.CTkFrame(
        frame_conteudo
    )

    card_faturacao.pack(
        padx=30,
        pady=20,
        fill="x"
    )

    titulo_faturacao = ctk.CTkLabel(
        card_faturacao,
        text="Faturação mensal",
        font=("Arial", 18, "bold")
    )

    titulo_faturacao.pack(
        pady=(20, 10)
    )

    # Frame para selecionar o mês e o ano
    frame_data = ctk.CTkFrame(
        card_faturacao,
        fg_color="transparent"
    )

    frame_data.pack(
        pady=5
    )

    meses = [
        "Janeiro",
        "Fevereiro",
        "Março",
        "Abril",
        "Maio",
        "Junho",
        "Julho",
        "Agosto",
        "Setembro",
        "Outubro",
        "Novembro",
        "Dezembro"
    ]

    # Data atual
    data_atual = datetime.now()

    # Seleção do mês
    combo_mes = ctk.CTkComboBox(
        frame_data,
        values=meses,
        width=140,
        command=lambda escolha: atualizar_faturacao(
            combo_mes,
            combo_ano,
            label_valor_faturacao
        )
    )

    combo_mes.pack(
        side="left",
        padx=5
    )

    combo_mes.set(
        meses[data_atual.month - 1]
    )

    # Anos disponíveis
    anos = [
        str(ano)
        for ano in range(
            data_atual.year - 5,
            data_atual.year + 2
        )
    ]

    # Seleção do ano
    combo_ano = ctk.CTkComboBox(
        frame_data,
        values=anos,
        width=100,
        command=lambda escolha: atualizar_faturacao(
            combo_mes,
            combo_ano,
            label_valor_faturacao
        )
    )

    combo_ano.pack(
        side="left",
        padx=5
    )

    combo_ano.set(
        str(data_atual.year)
    )

    # Valor da faturação
    label_valor_faturacao = ctk.CTkLabel(
        card_faturacao,
        text="0.00 €",
        font=("Arial", 30, "bold")
    )

    label_valor_faturacao.pack(
        pady=(15, 20)
    )

    # Apresenta a faturação do mês atual ao abrir o dashboard
    atualizar_faturacao(
        combo_mes,
        combo_ano,
        label_valor_faturacao
    )

    # Área dos alertas de revisão
    frame_alertas = ctk.CTkFrame(
        frame_conteudo
    )

    frame_alertas.pack(
        padx=30,
        pady=(0, 20),
        fill="x"
    )

    titulo_alertas = ctk.CTkLabel(
        frame_alertas,
        text="Alertas de revisão",
        font=("Arial", 18, "bold")
    )

    titulo_alertas.pack(
        pady=(15, 10)
    )

    if revisoes_proximas:

        for revisao in revisoes_proximas:
            texto = (
                f"{revisao[0]} {revisao[1]} "
                f"({revisao[2]}) - "
                f"Revisão: {revisao[3]}"
            )

            label_alerta = ctk.CTkLabel(
                frame_alertas,
                text=texto
            )

            label_alerta.pack(
                pady=5
            )

    else:
        label_sem_alertas = ctk.CTkLabel(
            frame_alertas,
            text="Não existem revisões previstas para os próximos 5 dias."
        )

        label_sem_alertas.pack(
            pady=(5, 15)
        )


# Mostra o dashboard na janela principal
def mostrar_dashboard(app, utilizador, voltar_login):

    # Frame principal do dashboard
    frame_dashboard = ctk.CTkFrame(app)

    frame_dashboard.pack(
        padx=20,
        pady=20,
        fill="both",
        expand=True
    )

    # Menu lateral
    frame_menu = ctk.CTkFrame(
        frame_dashboard,
        width=200
    )

    frame_menu.pack(
        side="left",
        fill="y",
        padx=(0, 10)
    )

    # Área principal onde será apresentado o conteúdo
    frame_conteudo = ctk.CTkFrame(
        frame_dashboard
    )

    frame_conteudo.pack(
        side="right",
        fill="both",
        expand=True
    )

    # Nome da aplicação no menu lateral
    titulo_menu = ctk.CTkLabel(
        frame_menu,
        text="LUXURY\nWHEELS",
        font=("Arial", 24, "bold")
    )

    titulo_menu.pack(pady=(30, 40))

    # Termina a sessão e regressa ao ecrã de login
    def sair():
        frame_dashboard.destroy()
        voltar_login(app)

    # Botão do dashboard
    botao_dashboard = ctk.CTkButton(
        frame_menu,
        text="Dashboard",
        width=160,
        command=lambda: mostrar_inicio(
            frame_conteudo,
            utilizador
        )
    )

    botao_dashboard.pack(padx=20, pady=10)

    botao_veiculos = ctk.CTkButton(
        frame_menu,
        text="Veículos",
        width=160,
        command=lambda: mostrar_veiculos(frame_conteudo)
    )

    botao_veiculos.pack(padx=20, pady=10)

    # Botão dos clientes
    botao_clientes = ctk.CTkButton(
        frame_menu,
        text="Clientes",
        width=160,
        command=lambda: mostrar_clientes(
            frame_conteudo
        )
    )

    botao_clientes.pack(padx=20, pady=10)

    # Botão das reservas
    botao_reservas = ctk.CTkButton(
        frame_menu,
        text="Reservas",
        width=160,
        command=lambda: mostrar_reservas(
            frame_conteudo
        )
    )

    botao_reservas.pack(padx=20, pady=10)

    # Botão dos pagamentos
    botao_pagamentos = ctk.CTkButton(
        frame_menu,
        text="Pagamentos",
        width=160,
        command=lambda: mostrar_pagamentos(
            frame_conteudo
        )
    )

    botao_pagamentos.pack(padx=20, pady=10)

    # Botao exportaçoes
    botao_exportacoes = ctk.CTkButton(
        frame_menu,
        text="Exportar Dados",
        command=lambda: mostrar_exportacoes(
            frame_conteudo
        )
    )

    botao_exportacoes.pack(
        padx=20,
        pady=10,
        fill="x"
    )

    # Botão para terminar a sessão
    botao_sair = ctk.CTkButton(
        frame_menu,
        text="Sair",
        width=160,
        command=sair
    )

    botao_sair.pack(
        padx=20,
        pady=(40, 20)
    )

    # Apresenta o conteúdo inicial do dashboard
    mostrar_inicio(
        frame_conteudo,
        utilizador
    )


def atualizar_faturacao(
    combo_mes,
    combo_ano,
    label_valor
):
    meses = {
        "Janeiro": 1,
        "Fevereiro": 2,
        "Março": 3,
        "Abril": 4,
        "Maio": 5,
        "Junho": 6,
        "Julho": 7,
        "Agosto": 8,
        "Setembro": 9,
        "Outubro": 10,
        "Novembro": 11,
        "Dezembro": 12
    }

    mes = meses[combo_mes.get()]
    ano = int(combo_ano.get())

    total = calcular_faturacao_mensal(
        mes,
        ano
    )

    label_valor.configure(
        text=f"{total:.2f} €"
    )

