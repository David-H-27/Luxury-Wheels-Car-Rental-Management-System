import sqlite3
from pathlib import Path
from datetime import datetime


# Caminho para o ficheiro da base de dados
DB_PATH = Path(__file__).parent / "luxury_wheels.db"


# Cria e devolve uma ligação à base de dados
def conectar():
    conexao = sqlite3.connect(DB_PATH)
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao


# Cria as tabelas necessárias na base de dados
def criar_tabelas():
    conexao = conectar()
    cursor = conexao.cursor()

    # Tabela dos utilizadores da aplicação
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS utilizadores (
            id_utilizador INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)
    #tabela dos clientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
        id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        nif TEXT UNIQUE,
        email TEXT UNIQUE,
        telefone TEXT,
        morada TEXT,
        data_registo TEXT NOT NULL
        )
    """)

    # Tabela dos veículos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS veiculos (
        id_veiculo INTEGER PRIMARY KEY AUTOINCREMENT,
        matricula TEXT NOT NULL UNIQUE,
        marca TEXT NOT NULL,
        modelo TEXT NOT NULL,
        categoria TEXT NOT NULL,
        tipo TEXT NOT NULL,
        numero_pessoas INTEGER NOT NULL,
        imagem TEXT,
        valor_diaria REAL NOT NULL,
        data_ultima_revisao TEXT NOT NULL,
        data_proxima_revisao TEXT NOT NULL,
        data_ultima_legalizacao TEXT NOT NULL,
        em_manutencao INTEGER NOT NULL DEFAULT 0
        )
    """)

    # Tabela das formas de pagamento
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS formas_pagamento (
            id_pagamento INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL UNIQUE
        )
    """)

    #tabela das reservas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservas (
            id_reserva INTEGER PRIMARY KEY AUTOINCREMENT,
            id_cliente INTEGER NOT NULL,
            id_veiculo INTEGER NOT NULL,
            id_pagamento INTEGER NOT NULL,
            data_inicio TEXT NOT NULL,
            data_fim TEXT NOT NULL,
            valor_total REAL NOT NULL,
            estado TEXT NOT NULL,
            data_reserva TEXT NOT NULL,
            
            FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
            FOREIGN KEY (id_veiculo) REFERENCES veiculos(id_veiculo),
            FOREIGN KEY (id_pagamento) REFERENCES formas_pagamento(id_pagamento)
        )
    """)

    # Guarda as alterações e fecha a ligação
    conexao.commit()
    conexao.close()


# Adiciona um novo utilizador à base de dados
def adicionar_utilizador(nome, username, password):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                INSERT INTO utilizadores (
                    nome,
                    username,
                    password
                )
                VALUES (?, ?, ?)
            """, (
            nome,
            username,
            password
        ))

        conexao.commit()

    finally:
        conexao.close()

# Valida os dados de login de um utilizador
def validar_login(username, password):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                SELECT id_utilizador, nome
                FROM utilizadores
                WHERE username = ?
                  AND password = ?
            """, (
            username,
            password
        ))

        utilizador = cursor.fetchone()
        return utilizador

    finally:
        conexao.close()


# Adiciona um novo cliente à base de dados
def adicionar_cliente(nome, nif, email, telefone, morada, data_registo):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
               INSERT INTO clientes (
                   nome,
                   nif,
                   email,
                   telefone,
                   morada,
                   data_registo
               )
               VALUES (?, ?, ?, ?, ?, ?)
           """, (
            nome,
            nif,
            email,
            telefone,
            morada,
            data_registo
        ))

        conexao.commit()

    finally:
        conexao.close()


# Obtém todos os clientes registados
def listar_clientes():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
               SELECT *
               FROM clientes
               ORDER BY nome
           """)

        clientes = cursor.fetchall()
        return clientes

    finally:
        conexao.close()


# Atualiza os dados de um cliente
def atualizar_cliente(id_cliente, nome, nif, email, telefone, morada):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                UPDATE clientes
                SET nome = ?,
                    nif = ?,
                    email = ?,
                    telefone = ?,
                    morada = ?
                WHERE id_cliente = ?
            """, (
            nome,
            nif,
            email,
            telefone,
            morada,
            id_cliente
        ))

        conexao.commit()

    finally:
        conexao.close()


# Elimina um cliente da base de dados
def eliminar_cliente(id_cliente):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                DELETE FROM clientes
                WHERE id_cliente = ?
            """, (
            id_cliente,
        ))

        conexao.commit()

    finally:
        conexao.close()

# Adiciona um novo veículo à base de dados
def adicionar_veiculo(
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
):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
               INSERT INTO veiculos (
                   matricula, marca, modelo, categoria, tipo, numero_pessoas,
                   imagem, valor_diaria, data_ultima_revisao,
                   data_proxima_revisao, data_ultima_legalizacao
               )
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
           """, (
            matricula, marca, modelo, categoria, tipo, numero_pessoas,
            imagem, valor_diaria, data_ultima_revisao,
            data_proxima_revisao, data_ultima_legalizacao
        ))

        conexao.commit()

    finally:
        conexao.close()

# Obtém todos os veículos registados
def listar_veiculos():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                SELECT *
                FROM veiculos
            """)

        veiculos = cursor.fetchall()
        return veiculos

    finally:
        conexao.close()

# Atualiza os dados de um veículo
def atualizar_veiculo(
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
):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                UPDATE veiculos
                SET matricula = ?,
                    marca = ?,
                    modelo = ?,
                    categoria = ?,
                    tipo = ?,
                    numero_pessoas = ?,
                    imagem = ?,
                    valor_diaria = ?,
                    data_ultima_revisao = ?,
                    data_proxima_revisao = ?,
                    data_ultima_legalizacao = ?,
                    em_manutencao = ?
                WHERE id_veiculo = ?
            """, (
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
            em_manutencao,
            id_veiculo
        ))

        conexao.commit()

    finally:
        conexao.close()

# Elimina um veículo da base de dados
def eliminar_veiculo(id_veiculo):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                DELETE FROM veiculos
                WHERE id_veiculo = ?
            """, (id_veiculo,))

        conexao.commit()

    finally:
        conexao.close()

# Adiciona uma nova forma de pagamento
def adicionar_forma_pagamento(descricao):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
               INSERT INTO formas_pagamento (
                   descricao
               )
               VALUES (?)
           """, (descricao,))

        conexao.commit()

    finally:
        conexao.close()

# Obtém todas as formas de pagamento registadas
def listar_formas_pagamento():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                SELECT *
                FROM formas_pagamento
            """)

        formas_pagamento = cursor.fetchall()
        return formas_pagamento

    finally:
        conexao.close()

# Atualiza uma forma de pagamento
def atualizar_forma_pagamento(id_pagamento, descricao):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
             UPDATE formas_pagamento
             SET descricao = ?
             WHERE id_pagamento = ?
         """, (
            descricao,
            id_pagamento
        ))

        conexao.commit()

    finally:
        conexao.close()

# Elimina uma forma de pagamento da base de dados
def eliminar_forma_pagamento(id_pagamento):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
             DELETE FROM formas_pagamento
             WHERE id_pagamento = ?
         """, (id_pagamento,))

        conexao.commit()

    finally:
        conexao.close()

# Obtém o valor diário de um veículo
def obter_valor_diaria(id_veiculo):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                SELECT valor_diaria
                FROM veiculos
                WHERE id_veiculo = ?
            """, (id_veiculo,))

        resultado = cursor.fetchone()

        if resultado:
            return resultado[0]

        return None

    finally:
        conexao.close()

# Calcula o número de dias de uma reserva
def calcular_dias_reserva(data_inicio, data_fim):
    inicio = datetime.strptime(data_inicio, "%Y-%m-%d")
    fim = datetime.strptime(data_fim, "%Y-%m-%d")

    diferenca = fim - inicio

    if diferenca.days <= 0:
        return None

    return diferenca.days

# Verifica se um veículo está disponível nas datas indicadas
def veiculo_disponivel(
    id_veiculo,
    data_inicio,
    data_fim,
    id_reserva_ignorar=None
):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        # Verifica se o veículo existe e se está em manutenção
        cursor.execute("""
            SELECT em_manutencao
            FROM veiculos
            WHERE id_veiculo = ?
        """, (id_veiculo,))

        resultado = cursor.fetchone()

        if resultado is None:
            return False

        if resultado[0] == 1:
            return False

        # Se estamos a criar uma nova reserva
        if id_reserva_ignorar is None:
            cursor.execute("""
                SELECT id_reserva
                FROM reservas
                WHERE id_veiculo = ?
                  AND estado = 'Ativa'
                  AND data_inicio < ?
                  AND data_fim > ?
            """, (
                id_veiculo,
                data_fim,
                data_inicio
            ))

        # Se estamos a editar uma reserva existente
        else:
            cursor.execute("""
                SELECT id_reserva
                FROM reservas
                WHERE id_veiculo = ?
                  AND estado = 'Ativa'
                  AND data_inicio < ?
                  AND data_fim > ?
                  AND id_reserva != ?
            """, (
                id_veiculo,
                data_fim,
                data_inicio,
                id_reserva_ignorar
            ))

        reserva_existente = cursor.fetchone()

        if reserva_existente:
            return False

        return True

    finally:
        conexao.close()

# Adiciona uma nova reserva à base de dados
def adicionar_reserva(
    id_cliente,
    id_veiculo,
    id_pagamento,
    data_inicio,
    data_fim
):
    # Obtém o valor diário do veículo
    valor_diaria = obter_valor_diaria(id_veiculo)

    if valor_diaria is None:
        return None

    # Calcula o número de dias da reserva
    numero_dias = calcular_dias_reserva(data_inicio, data_fim)

    if numero_dias is None:
        return None

    # Verifica se o veículo está disponível
    if not veiculo_disponivel(id_veiculo, data_inicio, data_fim):
        return None

    # Calcula o valor total da reserva
    valor_total = numero_dias * valor_diaria

    # Define automaticamente o estado e a data da reserva
    estado = "Ativa"
    data_reserva = datetime.now().strftime("%Y-%m-%d")

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            INSERT INTO reservas (
                id_cliente,
                id_veiculo,
                id_pagamento,
                data_inicio,
                data_fim,
                valor_total,
                estado,
                data_reserva
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            id_cliente,
            id_veiculo,
            id_pagamento,
            data_inicio,
            data_fim,
            valor_total,
            estado,
            data_reserva
        ))

        conexao.commit()

        return valor_total

    finally:
        conexao.close()


# Obtém todas as reservas com os respetivos dados
def listar_reservas():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT
                reservas.id_reserva,
                clientes.nome,
                veiculos.marca,
                veiculos.modelo,
                formas_pagamento.descricao,
                reservas.data_inicio,
                reservas.data_fim,
                reservas.valor_total,
                reservas.estado,
                reservas.data_reserva,
                reservas.id_cliente,
                reservas.id_veiculo,
                reservas.id_pagamento
            FROM reservas
            JOIN clientes
                ON reservas.id_cliente = clientes.id_cliente
            JOIN veiculos
                ON reservas.id_veiculo = veiculos.id_veiculo
            JOIN formas_pagamento
                ON reservas.id_pagamento = formas_pagamento.id_pagamento
        """)

        reservas = cursor.fetchall()

        return reservas

    finally:
        conexao.close()

# Atualiza os dados de uma reserva
def atualizar_reserva(
    id_reserva,
    id_cliente,
    id_veiculo,
    id_pagamento,
    data_inicio,
    data_fim,
    estado
):
    # Obtém o valor diário do veículo
    valor_diaria = obter_valor_diaria(id_veiculo)

    if valor_diaria is None:
        return None

    # Calcula o número de dias da reserva
    numero_dias = calcular_dias_reserva(data_inicio, data_fim)

    if numero_dias is None:
        return None

    # Verifica a disponibilidade, ignorando a própria reserva
    if not veiculo_disponivel(
        id_veiculo,
        data_inicio,
        data_fim,
        id_reserva
    ):
        return None

    # Recalcula o valor total
    valor_total = numero_dias * valor_diaria

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
               UPDATE reservas
               SET id_cliente = ?,
                   id_veiculo = ?,
                   id_pagamento = ?,
                   data_inicio = ?,
                   data_fim = ?,
                   valor_total = ?,
                   estado = ?
               WHERE id_reserva = ?
           """, (
            id_cliente,
            id_veiculo,
            id_pagamento,
            data_inicio,
            data_fim,
            valor_total,
            estado,
            id_reserva
        ))

        conexao.commit()

        return valor_total

    finally:
        conexao.close()

# Elimina uma reserva da base de dados
def eliminar_reserva(id_reserva):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
                DELETE FROM reservas
                WHERE id_reserva = ?
            """, (id_reserva,))

        conexao.commit()

    finally:
        conexao.close()

# Cancela uma reserva
def cancelar_reserva(id_reserva):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            UPDATE reservas
            SET estado = ?
            WHERE id_reserva = ?
        """, (
            "Cancelada",
            id_reserva
        ))

        conexao.commit()

    finally:
        conexao.close()


def contar_veiculos_disponiveis():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM veiculos
            WHERE em_manutencao = 0
            AND id_veiculo NOT IN (
                SELECT id_veiculo
                FROM reservas
                WHERE estado = 'Ativa'
                AND DATE('now') >= data_inicio
                AND DATE('now') < data_fim
            )
        """)

        resultado = cursor.fetchone()

        return resultado[0]

    finally:
        conexao.close()


def contar_clientes():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM clientes
        """)

        resultado = cursor.fetchone()

        return resultado[0]

    finally:
        conexao.close()


def contar_reservas_ativas():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*)
            FROM reservas
            WHERE estado = 'Ativa'
        """)

        resultado = cursor.fetchone()

        return resultado[0]

    finally:
        conexao.close()


def calcular_faturacao_mensal(mes, ano):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT SUM(valor_total)
            FROM reservas
            WHERE estado != 'Cancelada'
            AND strftime('%m', data_inicio) = ?
            AND strftime('%Y', data_inicio) = ?
        """, (
            f"{mes:02d}",
            str(ano)
        ))

        resultado = cursor.fetchone()

        if resultado[0] is None:
            return 0

        return resultado[0]

    finally:
        conexao.close()


def listar_revisoes_proximas():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT
                marca,
                modelo,
                matricula,
                data_proxima_revisao
            FROM veiculos
            WHERE data_proxima_revisao IS NOT NULL
            AND DATE(data_proxima_revisao)
                BETWEEN DATE('now') AND DATE('now', '+5 days')
            ORDER BY data_proxima_revisao ASC
        """)

        return cursor.fetchall()

    finally:
        conexao.close()


if __name__ == "__main__":
    criar_tabelas()
    print("Base de dados e tabelas criadas com sucesso!")

