import customtkinter as ctk

from database.database import (
    listar_veiculos,
    adicionar_veiculo,
    atualizar_veiculo,
    eliminar_veiculo
)

from datetime import datetime

import sqlite3

from tkinter import filedialog , messagebox

from pathlib import Path

import shutil

import re

def matricula_valida(matricula):
    padrao = r"^([A-Z]{2}|\d{2})-([A-Z]{2}|\d{2})-([A-Z]{2}|\d{2})$"

    if re.fullmatch(padrao, matricula.upper()) is None:
        return False

    # Tem de existir pelo menos uma letra e um número
    tem_letra = any(
        caractere.isalpha()
        for caractere in matricula
    )

    tem_numero = any(
        caractere.isdigit()
        for caractere in matricula
    )

    return tem_letra and tem_numero

def selecionar_imagem(caminho_imagem, label_imagem):
    ficheiro = filedialog.askopenfilename(
        title="Selecionar imagem do veículo",
        filetypes=[
            ("Imagens", "*.jpg *.jpeg *.png"),
            ("Todos os ficheiros", "*.*")
        ]
    )

    if ficheiro:
        caminho_imagem.set(ficheiro)

        label_imagem.configure(
            text=Path(ficheiro).name
        )

# Guarda um novo veículo na base de dados
def guardar_veiculo(
    entrada_matricula,
    entrada_marca,
    entrada_modelo,
    entrada_categoria,
    entrada_tipo,
    entrada_numero_pessoas,
    entrada_valor_diaria,
    entrada_ultima_revisao,
    entrada_proxima_revisao,
    entrada_ultima_legalizacao,
    caminho_imagem,
    mensagem_erro,
    janela_adicionar,
    frame_conteudo
):

    # Recolhe os dados do formulário
    matricula = entrada_matricula.get().upper()
    marca = entrada_marca.get()
    modelo = entrada_modelo.get()
    categoria = entrada_categoria.get()
    tipo = entrada_tipo.get()
    numero_pessoas = entrada_numero_pessoas.get()
    valor_diaria = entrada_valor_diaria.get()
    data_ultima_revisao = entrada_ultima_revisao.get()
    data_proxima_revisao = entrada_proxima_revisao.get()
    data_ultima_legalizacao = entrada_ultima_legalizacao.get()

    #verifica campos vazios
    if (
            not matricula
            or not marca
            or not modelo
            or not categoria
            or not tipo
            or not numero_pessoas
            or not valor_diaria
            or not data_ultima_revisao
            or not data_proxima_revisao
            or not data_ultima_legalizacao
    ):
        mensagem_erro.configure(
            text="Preencha todos os campos."
        )
        return

    # Valida o formato da matrícula
    if not matricula_valida(matricula):
        mensagem_erro.configure(
            text="A matrícula deve ter o formato AA-00-AA."
        )
        return


    # Converte e valida os campos numéricos
    try:
        numero_pessoas = int(numero_pessoas)
        valor_diaria = float(
            valor_diaria.replace(",", ".")
        )
    except ValueError:
        mensagem_erro.configure(
            text="Número de pessoas e valor diário devem ser números."
        )
        return

    # Verifica se os valores são superiores a zero
    if numero_pessoas <= 0:
        mensagem_erro.configure(
            text="O número de pessoas deve ser superior a 0."
        )
        return

    if valor_diaria <= 0:
        mensagem_erro.configure(
            text="O valor diário deve ser superior a 0."
        )
        return

    # Valida as datas
    try:
        ultima_revisao = datetime.strptime(
            data_ultima_revisao,
            "%Y-%m-%d"
        )

        proxima_revisao = datetime.strptime(
            data_proxima_revisao,
            "%Y-%m-%d"
        )

        datetime.strptime(
            data_ultima_legalizacao,
            "%Y-%m-%d"
        )

    except ValueError:
        mensagem_erro.configure(
            text="As datas devem estar no formato AAAA-MM-DD."
        )
        return

    # Verifica se a próxima revisão é posterior à última
    if proxima_revisao <= ultima_revisao:
        mensagem_erro.configure(
            text="A próxima revisão deve ser posterior à última revisão."
        )
        return

    # Prepara o caminho da imagem
    imagem = None
    ficheiro_origem = caminho_imagem.get()

    if ficheiro_origem:
        pasta_imagens = (
                Path(__file__).parent.parent
                / "assets"
                / "imagens"
        )

        pasta_imagens.mkdir(
            parents=True,
            exist_ok=True
        )

        # Obtém a extensão da imagem original
        extensao = Path(ficheiro_origem).suffix.lower()

        # Usa a matrícula como nome da imagem
        nome_ficheiro = f"{matricula}{extensao}"

        ficheiro_destino = (
                pasta_imagens / nome_ficheiro
        )

        imagem = f"assets/imagens/{nome_ficheiro}"

    # Tenta guardar o veículo na base de dados
    try:
        adicionar_veiculo(
            matricula,
            marca,
            modelo,
            categoria,
            tipo,
            numero_pessoas,
            imagem,
            valor_diaria,
            data_ultima_revisao,
            data_proxima_revisao,
            data_ultima_legalizacao
        )

    except sqlite3.IntegrityError:
        mensagem_erro.configure(
            text="Já existe um veículo com essa matrícula."
        )
        return

    # Copia a imagem para a pasta do projeto
    if ficheiro_origem:
        shutil.copy2(
            ficheiro_origem,
            ficheiro_destino
        )

    # Fecha a janela
    janela_adicionar.destroy()

    # Atualiza a lista
    mostrar_veiculos(frame_conteudo)


def abrir_formulario_adicionar(frame_conteudo):
    janela_adicionar = ctk.CTkToplevel(frame_conteudo)

    janela_adicionar.title("Adicionar Veículo")
    janela_adicionar.geometry("550x700")

    janela_adicionar.transient(
        frame_conteudo.winfo_toplevel()
    )

    # Título do formulário
    titulo_formulario = ctk.CTkLabel(
        janela_adicionar,
        text="Adicionar Veículo",
        font=("Arial", 24, "bold")
    )

    titulo_formulario.pack(pady=(20, 20))

    # Frame para organizar os campos do formulário
    frame_formulario = ctk.CTkFrame(
        janela_adicionar
    )

    frame_formulario.pack(
        padx=20,
        pady=10,
        fill="both",
        expand=True
    )

    # campo matricula
    label_matricula = ctk.CTkLabel(
        frame_formulario,
        text="Matrícula:"
    )

    label_matricula.grid(
        row=0,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_matricula = ctk.CTkEntry(
        frame_formulario,
        width=250
    )

    entrada_matricula.grid(
        row=0,
        column=1,
        padx=10,
        pady=10
    )

    # campo marca
    label_marca = ctk.CTkLabel(
        frame_formulario,
        text="Marca:"
    )

    label_marca.grid(
        row=1,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_marca = ctk.CTkEntry(
        frame_formulario,
        width=250
    )

    entrada_marca.grid(
        row=1,
        column=1,
        padx=10,
        pady=10
    )

    # campo modelo
    label_modelo = ctk.CTkLabel(
        frame_formulario,
        text="Modelo:"
    )

    label_modelo.grid(
        row=2,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_modelo = ctk.CTkEntry(
        frame_formulario,
        width=250
    )

    entrada_modelo.grid(
        row=2,
        column=1,
        padx=10,
        pady=10
    )

    # Campo categoria
    label_categoria = ctk.CTkLabel(
        frame_formulario,
        text="Categoria:"
    )

    label_categoria.grid(
        row=3,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_categoria = ctk.CTkComboBox(
        frame_formulario,
        values=["SUV", "Sedan", "Desportivo", "Luxo"],
        width=250
    )

    entrada_categoria.grid(
        row=3,
        column=1,
        padx=10,
        pady=10
    )

    # Campo tipo
    label_tipo = ctk.CTkLabel(
        frame_formulario,
        text="Tipo:"
    )

    label_tipo.grid(
        row=4,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_tipo = ctk.CTkComboBox(
        frame_formulario,
        values=["Automático", "Manual"],
        width=250
    )

    entrada_tipo.grid(
        row=4,
        column=1,
        padx=10,
        pady=10
    )

    # Campo número de pessoas
    label_numero_pessoas = ctk.CTkLabel(
        frame_formulario,
        text="Número de pessoas:"
    )

    label_numero_pessoas.grid(
        row=5,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_numero_pessoas = ctk.CTkEntry(
        frame_formulario,
        width=250
    )

    entrada_numero_pessoas.grid(
        row=5,
        column=1,
        padx=10,
        pady=10
    )

    # Campo valor diário
    label_valor_diaria = ctk.CTkLabel(
        frame_formulario,
        text="Valor diário:"
    )

    label_valor_diaria.grid(
        row=6,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_valor_diaria = ctk.CTkEntry(
        frame_formulario,
        width=250,
        placeholder_text="Ex: 120.00"
    )

    entrada_valor_diaria.grid(
        row=6,
        column=1,
        padx=10,
        pady=10
    )

    # Campo data da última revisão
    label_ultima_revisao = ctk.CTkLabel(
        frame_formulario,
        text="Última revisão:"
    )

    label_ultima_revisao.grid(
        row=7,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_ultima_revisao = ctk.CTkEntry(
        frame_formulario,
        width=250,
        placeholder_text="AAAA-MM-DD"
    )

    entrada_ultima_revisao.grid(
        row=7,
        column=1,
        padx=10,
        pady=10
    )

    # Campo data da próxima revisão
    label_proxima_revisao = ctk.CTkLabel(
        frame_formulario,
        text="Próxima revisão:"
    )

    label_proxima_revisao.grid(
        row=8,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_proxima_revisao = ctk.CTkEntry(
        frame_formulario,
        width=250,
        placeholder_text="AAAA-MM-DD"
    )

    entrada_proxima_revisao.grid(
        row=8,
        column=1,
        padx=10,
        pady=10
    )

    # Campo data da última legalização
    label_ultima_legalizacao = ctk.CTkLabel(
        frame_formulario,
        text="Última legalização:"
    )

    label_ultima_legalizacao.grid(
        row=9,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_ultima_legalizacao = ctk.CTkEntry(
        frame_formulario,
        width=250,
        placeholder_text="AAAA-MM-DD"
    )

    entrada_ultima_legalizacao.grid(
        row=9,
        column=1,
        padx=10,
        pady=10
    )

    caminho_imagem = ctk.StringVar(value="")

    # Seleção da imagem do veículo
    botao_imagem = ctk.CTkButton(
        frame_formulario,
        text="Selecionar imagem",
        command=lambda: selecionar_imagem(
            caminho_imagem,
            label_imagem
        )
    )

    botao_imagem.grid(
        row=10,
        column=0,
        padx=10,
        pady=10
    )

    label_imagem = ctk.CTkLabel(
        frame_formulario,
        text="Nenhuma imagem selecionada"
    )

    label_imagem.grid(
        row=10,
        column=1,
        padx=10,
        pady=10
    )

    # Mensagem para apresentar erros no formulário
    mensagem_erro = ctk.CTkLabel(
        frame_formulario,
        text="",
        text_color="red"
    )

    mensagem_erro.grid(
        row=11,
        column=0,
        columnspan=2,
        pady=5
    )

    botao_guardar = ctk.CTkButton(
        frame_formulario,
        text="Guardar Veículo",
        command=lambda: guardar_veiculo(
            entrada_matricula,
            entrada_marca,
            entrada_modelo,
            entrada_categoria,
            entrada_tipo,
            entrada_numero_pessoas,
            entrada_valor_diaria,
            entrada_ultima_revisao,
            entrada_proxima_revisao,
            entrada_ultima_legalizacao,
            caminho_imagem,
            mensagem_erro,
            janela_adicionar,
            frame_conteudo
        )
    )

    botao_guardar.grid(
        row=12,
        column=0,
        columnspan=2,
        padx=10,
        pady=20
    )


def guardar_alteracoes_veiculo(
    id_veiculo,
    imagem_atual,
    caminho_nova_imagem,
    entrada_matricula,
    entrada_marca,
    entrada_modelo,
    entrada_categoria,
    entrada_tipo,
    entrada_numero_pessoas,
    entrada_valor_diaria,
    entrada_ultima_revisao,
    entrada_proxima_revisao,
    entrada_ultima_legalizacao,
    entrada_manutencao,
    mensagem_erro,
    janela_editar,
    frame_conteudo
):
    # Recolhe os dados do formulário
    matricula = entrada_matricula.get().upper()
    marca = entrada_marca.get()
    modelo = entrada_modelo.get()
    categoria = entrada_categoria.get()
    tipo = entrada_tipo.get()
    numero_pessoas = entrada_numero_pessoas.get()
    valor_diaria = entrada_valor_diaria.get()
    data_ultima_revisao = entrada_ultima_revisao.get()
    data_proxima_revisao = entrada_proxima_revisao.get()
    data_ultima_legalizacao = entrada_ultima_legalizacao.get()

    # Verifica campos vazios
    if (
        not matricula
        or not marca
        or not modelo
        or not categoria
        or not tipo
        or not numero_pessoas
        or not valor_diaria
        or not data_ultima_revisao
        or not data_proxima_revisao
        or not data_ultima_legalizacao
    ):
        mensagem_erro.configure(
            text="Preencha todos os campos."
        )
        return

    # Valida o formato da matrícula
    if not matricula_valida(matricula):
        mensagem_erro.configure(
            text="A matrícula deve ter o formato AA-00-AA."
        )
        return

    # Valida os campos numéricos
    try:
        numero_pessoas = int(numero_pessoas)
        valor_diaria = float(
            valor_diaria.replace(",", ".")
        )
    except ValueError:
        mensagem_erro.configure(
            text="Número de pessoas e valor diário devem ser números."
        )
        return

    if numero_pessoas <= 0:
        mensagem_erro.configure(
            text="O número de pessoas deve ser superior a 0."
        )
        return

    if valor_diaria <= 0:
        mensagem_erro.configure(
            text="O valor diário deve ser superior a 0."
        )
        return

    # Valida as datas
    try:
        ultima_revisao = datetime.strptime(
            data_ultima_revisao,
            "%Y-%m-%d"
        )

        proxima_revisao = datetime.strptime(
            data_proxima_revisao,
            "%Y-%m-%d"
        )

        datetime.strptime(
            data_ultima_legalizacao,
            "%Y-%m-%d"
        )

    except ValueError:
        mensagem_erro.configure(
            text="As datas devem estar no formato AAAA-MM-DD."
        )
        return

    if proxima_revisao <= ultima_revisao:
        mensagem_erro.configure(
            text="A próxima revisão deve ser posterior à última revisão."
        )
        return

    # Converte manutenção para 0 ou 1
    if entrada_manutencao.get() == "Sim":
        em_manutencao = 1
    else:
        em_manutencao = 0

    # Mantém a imagem atual por defeito
    imagem = imagem_atual
    ficheiro_origem = caminho_nova_imagem.get()
    ficheiro_destino = None
    ficheiro_antigo = None

    # Prepara a nova imagem, caso tenha sido selecionada
    if ficheiro_origem:
        pasta_imagens = (
                Path(__file__).parent.parent
                / "assets"
                / "imagens"
        )

        pasta_imagens.mkdir(
            parents=True,
            exist_ok=True
        )

        extensao = Path(ficheiro_origem).suffix.lower()
        nome_ficheiro = f"{matricula}{extensao}"

        ficheiro_destino = (
                pasta_imagens / nome_ficheiro
        )

        imagem = f"assets/imagens/{nome_ficheiro}"

    # Prepara a mudança do nome da imagem se a matrícula mudou
    elif imagem_atual:
        ficheiro_antigo = (
                Path(__file__).parent.parent
                / imagem_atual
        )

        extensao = ficheiro_antigo.suffix.lower()
        nome_ficheiro = f"{matricula}{extensao}"

        ficheiro_destino = (
                ficheiro_antigo.parent
                / nome_ficheiro
        )

        imagem = f"assets/imagens/{nome_ficheiro}"

    # Atualiza os dados na base de dados
    try:
        atualizar_veiculo(
            id_veiculo,
            matricula,
            marca,
            modelo,
            categoria,
            tipo,
            numero_pessoas,
            imagem,
            valor_diaria,
            data_ultima_revisao,
            data_proxima_revisao,
            data_ultima_legalizacao,
            em_manutencao
        )

    except sqlite3.IntegrityError:
        mensagem_erro.configure(
            text="Já existe um veículo com essa matrícula."
        )
        return

    # Substitui a imagem antiga pela nova
    if ficheiro_origem:
        ficheiro_antigo = None

        if imagem_atual:
            ficheiro_antigo = (
                    Path(__file__).parent.parent
                    / imagem_atual
            )

        shutil.copy2(
            ficheiro_origem,
            ficheiro_destino
        )

        if (
                ficheiro_antigo
                and ficheiro_antigo.exists()
                and ficheiro_antigo != ficheiro_destino
        ):
            ficheiro_antigo.unlink()

    # Renomeia a imagem se a matrícula tiver sido alterada
    elif (
            ficheiro_antigo
            and ficheiro_antigo.exists()
            and ficheiro_antigo != ficheiro_destino
    ):
        ficheiro_antigo.rename(
            ficheiro_destino
        )


    janela_editar.destroy()
    mostrar_veiculos(frame_conteudo)


def abrir_formulario_editar(frame_conteudo, veiculo):
    # Cria a janela de edição
    janela_editar = ctk.CTkToplevel(frame_conteudo)

    janela_editar.title("Editar Veículo")
    janela_editar.geometry("550x700")

    janela_editar.transient(
        frame_conteudo.winfo_toplevel()
    )

    janela_editar.grab_set()
    janela_editar.focus_force()


    # Título
    titulo = ctk.CTkLabel(
        janela_editar,
        text="Editar Veículo",
        font=("Arial", 24, "bold")
    )

    titulo.pack(
        pady=(20, 20)
    )


    # Frame do formulário
    frame_formulario = ctk.CTkScrollableFrame(
        janela_editar
    )

    frame_formulario.pack(
        padx=20,
        pady=(0, 20),
        fill="both",
        expand=True
    )

    # Campo matrícula
    label_matricula = ctk.CTkLabel(
        frame_formulario,
        text="Matrícula:"
    )

    label_matricula.grid(
        row=0,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_matricula = ctk.CTkEntry(
        frame_formulario,
        width=250
    )

    entrada_matricula.grid(
        row=0,
        column=1,
        padx=10,
        pady=10
    )

    # Preenche com a matrícula atual
    entrada_matricula.insert(
        0,
        veiculo[1]
    )

    # Campo marca
    label_marca = ctk.CTkLabel(
        frame_formulario,
        text="Marca:"
    )

    label_marca.grid(
        row=1,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_marca = ctk.CTkEntry(
        frame_formulario,
        width=250
    )

    entrada_marca.grid(
        row=1,
        column=1,
        padx=10,
        pady=10
    )

    # Preenche com a marca atual
    entrada_marca.insert(
        0,
        veiculo[2]
    )

    # Campo modelo
    label_modelo = ctk.CTkLabel(
        frame_formulario,
        text="Modelo:"
    )

    label_modelo.grid(
        row=2,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_modelo = ctk.CTkEntry(
        frame_formulario,
        width=250
    )

    entrada_modelo.grid(
        row=2,
        column=1,
        padx=10,
        pady=10
    )

    # Preenche com o modelo atual
    entrada_modelo.insert(
        0,
        veiculo[3]
    )

    # Categoria
    label_categoria = ctk.CTkLabel(
        frame_formulario,
        text="Categoria:"
    )
    label_categoria.grid(
        row=3,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_categoria = ctk.CTkComboBox(
        frame_formulario,
        values=["SUV", "Sedan", "Desportivo", "Luxo"],
        width=250
    )
    entrada_categoria.grid(
        row=3,
        column=1,
        padx=10,
        pady=10
    )
    entrada_categoria.set(veiculo[4])

    # Tipo
    label_tipo = ctk.CTkLabel(
        frame_formulario,
        text="Tipo:"
    )
    label_tipo.grid(
        row=4,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_tipo = ctk.CTkComboBox(
        frame_formulario,
        values=["Automático", "Manual"],
        width=250
    )
    entrada_tipo.grid(
        row=4,
        column=1,
        padx=10,
        pady=10
    )
    entrada_tipo.set(veiculo[5])

    # Número de pessoas
    label_numero_pessoas = ctk.CTkLabel(
        frame_formulario,
        text="Número de pessoas:"
    )
    label_numero_pessoas.grid(
        row=5,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_numero_pessoas = ctk.CTkEntry(
        frame_formulario,
        width=250
    )
    entrada_numero_pessoas.grid(
        row=5,
        column=1,
        padx=10,
        pady=10
    )
    entrada_numero_pessoas.insert(
        0,
        str(veiculo[6])
    )

    # Valor diário
    label_valor_diaria = ctk.CTkLabel(
        frame_formulario,
        text="Valor diário:"
    )
    label_valor_diaria.grid(
        row=6,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_valor_diaria = ctk.CTkEntry(
        frame_formulario,
        width=250
    )
    entrada_valor_diaria.grid(
        row=6,
        column=1,
        padx=10,
        pady=10
    )
    entrada_valor_diaria.insert(
        0,
        str(veiculo[8])
    )

    # Última revisão
    label_ultima_revisao = ctk.CTkLabel(
        frame_formulario,
        text="Última revisão:"
    )
    label_ultima_revisao.grid(
        row=7,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_ultima_revisao = ctk.CTkEntry(
        frame_formulario,
        width=250
    )
    entrada_ultima_revisao.grid(
        row=7,
        column=1,
        padx=10,
        pady=10
    )
    entrada_ultima_revisao.insert(
        0,
        veiculo[9]
    )

    # Próxima revisão
    label_proxima_revisao = ctk.CTkLabel(
        frame_formulario,
        text="Próxima revisão:"
    )
    label_proxima_revisao.grid(
        row=8,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_proxima_revisao = ctk.CTkEntry(
        frame_formulario,
        width=250
    )
    entrada_proxima_revisao.grid(
        row=8,
        column=1,
        padx=10,
        pady=10
    )
    entrada_proxima_revisao.insert(
        0,
        veiculo[10]
    )

    # Última legalização
    label_ultima_legalizacao = ctk.CTkLabel(
        frame_formulario,
        text="Última legalização:"
    )
    label_ultima_legalizacao.grid(
        row=9,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_ultima_legalizacao = ctk.CTkEntry(
        frame_formulario,
        width=250
    )
    entrada_ultima_legalizacao.grid(
        row=9,
        column=1,
        padx=10,
        pady=10
    )
    entrada_ultima_legalizacao.insert(
        0,
        veiculo[11]
    )

    # Manutenção
    label_manutencao = ctk.CTkLabel(
        frame_formulario,
        text="Em manutenção:"
    )
    label_manutencao.grid(
        row=10,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    entrada_manutencao = ctk.CTkComboBox(
        frame_formulario,
        values=["Não", "Sim"],
        width=250
    )
    entrada_manutencao.grid(
        row=10,
        column=1,
        padx=10,
        pady=10
    )

    if veiculo[12] == 1:
        entrada_manutencao.set("Sim")
    else:
        entrada_manutencao.set("Não")

    # Imagem atual
    label_imagem = ctk.CTkLabel(
        frame_formulario,
        text="Imagem atual:"
    )
    label_imagem.grid(
        row=11,
        column=0,
        padx=10,
        pady=10,
        sticky="w"
    )

    caminho_nova_imagem = ctk.StringVar(value="")

    botao_imagem = ctk.CTkButton(
        frame_formulario,
        text="Alterar imagem",
        command=lambda: selecionar_imagem(
            caminho_nova_imagem,
            imagem_atual
        )
    )

    botao_imagem.grid(
        row=12,
        column=0,
        columnspan=2,
        padx=10,
        pady=10
    )

    if veiculo[7]:
        nome_imagem = Path(veiculo[7]).name
    else:
        nome_imagem = "Sem imagem"

    imagem_atual = ctk.CTkLabel(
        frame_formulario,
        text=nome_imagem
    )
    imagem_atual.grid(
        row=11,
        column=1,
        padx=10,
        pady=10
    )

    mensagem_erro = ctk.CTkLabel(
        frame_formulario,
        text="",
        text_color="red"
    )

    mensagem_erro.grid(
        row=13,
        column=0,
        columnspan=2,
        pady=5
    )

    botao_guardar = ctk.CTkButton(
        frame_formulario,
        text="Guardar Alterações",
        command=lambda: guardar_alteracoes_veiculo(
            veiculo[0],
            veiculo[7],
            caminho_nova_imagem,
            entrada_matricula,
            entrada_marca,
            entrada_modelo,
            entrada_categoria,
            entrada_tipo,
            entrada_numero_pessoas,
            entrada_valor_diaria,
            entrada_ultima_revisao,
            entrada_proxima_revisao,
            entrada_ultima_legalizacao,
            entrada_manutencao,
            mensagem_erro,
            janela_editar,
            frame_conteudo
        )
    )

    botao_guardar.grid(
        row=14,
        column=0,
        columnspan=2,
        padx=10,
        pady=20
    )

def confirmar_eliminar_veiculo(frame_conteudo, veiculo):

    resposta = messagebox.askyesno(
        "Eliminar Veículo",
        f"Tem a certeza que pretende eliminar o veículo {veiculo[1]}?"
    )

    if not resposta:
        return

    # Elimina o veículo da base de dados
    try:
        eliminar_veiculo(veiculo[0])

    #Quando veiculo tem reserva
    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Não foi possível eliminar",
            "Este veículo não pode ser eliminado porque tem reservas associadas."
        )
        return

    # Elimina a imagem do veículo, caso exista
    if veiculo[7]:
        ficheiro_imagem = (
            Path(__file__).parent.parent
            / veiculo[7]
        )

        if ficheiro_imagem.exists():
            ficheiro_imagem.unlink()

    # Atualiza a lista de veículos
    mostrar_veiculos(frame_conteudo)


# Mostra a área de gestão dos veículos
def mostrar_veiculos(frame_conteudo):

    # Remove o conteúdo atual
    for widget in frame_conteudo.winfo_children():
        widget.destroy()


    # Título da página
    titulo = ctk.CTkLabel(
        frame_conteudo,
        text="Gestão de Veículos",
        font=("Arial", 32, "bold")
    )

    titulo.pack(pady=(40, 10))

    # Botão para adicionar um novo veículo
    botao_adicionar = ctk.CTkButton(
        frame_conteudo,
        text="+ Adicionar Veículo",
        command=lambda: abrir_formulario_adicionar(frame_conteudo)
    )

    botao_adicionar.pack(pady=10)


    veiculos = listar_veiculos()

    # Frame onde será apresentada a lista de veículos
    frame_lista = ctk.CTkScrollableFrame(
        frame_conteudo
    )

    frame_lista.pack(
        padx=20,
        pady=10,
        fill="both",
        expand=True
    )

    # Cabeçalhos da lista
    cabecalhos = [
        "Matrícula",
        "Marca",
        "Modelo",
        "Categoria",
        "Valor/Dia",
        "Manutenção"
    ]

    for coluna, texto in enumerate(cabecalhos):
        label = ctk.CTkLabel(
            frame_lista,
            text=texto,
            font=("Arial", 14, "bold")
        )

        label.grid(
            row=0,
            column=coluna,
            padx=10,
            pady=10
        )

    for linha, veiculo in enumerate(veiculos, start=1):

        manutencao = "Sim" if veiculo[12] == 1 else "Não"

        dados = [
            veiculo[1],
            veiculo[2],
            veiculo[3],
            veiculo[4],
            f"{veiculo[8]:.2f} €",
            manutencao
        ]

        #botao editar
        botao_editar = ctk.CTkButton(
            frame_lista,
            text="Editar",
            width=70,
            command=lambda v=veiculo: abrir_formulario_editar(
                frame_conteudo,
                v
            )
        )

        botao_editar.grid(
            row=linha,
            column=6,
            padx=5,
            pady=5
        )

        #botao eliminar
        botao_eliminar = ctk.CTkButton(
            frame_lista,
            text="Eliminar",
            width=70,
            command=lambda v=veiculo: confirmar_eliminar_veiculo(
                frame_conteudo,
                v
            )
        )

        botao_eliminar.grid(
            row=linha,
            column=7,
            padx=5,
            pady=5
        )

        for coluna, valor in enumerate(dados):
            label = ctk.CTkLabel(
                frame_lista,
                text=valor
            )

            label.grid(
                row=linha,
                column=coluna,
                padx=10,
                pady=8
            )







