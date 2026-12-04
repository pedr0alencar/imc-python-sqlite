import math
import sqlite3
from contextlib import closing
from pathlib import Path

BANCO = Path(__file__).resolve().with_name('imc.db')


def criar_banco():
    with closing(sqlite3.connect(BANCO)) as conexao, conexao:
        conexao.execute('''
            CREATE TABLE IF NOT EXISTS calculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                peso REAL NOT NULL,
                altura REAL NOT NULL,
                imc REAL NOT NULL,
                classificacao TEXT NOT NULL,
                data TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')


def classificar_imc(imc):
    if imc < 18.5:
        return 'Abaixo do peso'
    if imc < 25:
        return 'Peso normal'
    if imc < 30:
        return 'Sobrepeso'
    if imc < 35:
        return 'Obesidade grau I'
    if imc < 40:
        return 'Obesidade grau II'
    return 'Obesidade grau III'


def calcular_imc(peso, altura):
    if not all(math.isfinite(v) and v > 0 for v in (peso, altura)):
        raise ValueError('Peso e altura devem ser positivos e finitos.')
    try:
        imc = peso / (altura ** 2)
    except (OverflowError, ZeroDivisionError):
        raise ValueError('Valores fora do intervalo permitido.') from None
    if not math.isfinite(imc) or imc <= 0:
        raise ValueError('Valores fora do intervalo permitido.')
    return imc


def cadastrar():
    nome = input('Nome do paciente: ').strip()
    if not nome:
        print('Informe um nome válido.')
        return
    try:
        peso = float(input('Peso (kg): ').replace(',', '.'))
        altura = float(input('Altura (m): ').replace(',', '.'))
        imc = calcular_imc(peso, altura)
    except ValueError:
        print('Informe peso e altura numéricos, positivos e válidos.')
        return

    classificacao = classificar_imc(imc)
    with closing(sqlite3.connect(BANCO)) as conexao, conexao:
        conexao.execute('''
            INSERT INTO calculos (nome, peso, altura, imc, classificacao)
            VALUES (?, ?, ?, ?, ?)
        ''', (nome, peso, altura, imc, classificacao))
    print(f'\nIMC: {imc:.2f} | {classificacao}')
    print('Resultado salvo no banco de dados.')


def consultar():
    with closing(sqlite3.connect(BANCO)) as conexao:
        registros = conexao.execute('''
            SELECT id, nome, peso, altura, imc, classificacao, data
            FROM calculos ORDER BY id DESC
        ''').fetchall()
    if not registros:
        print('Nenhum cálculo cadastrado.')
        return
    for id_, nome, peso, altura, imc, classificacao, data in registros:
        print(f'{id_} | {nome} | {peso:g} kg | {altura:g} m | '
              f'IMC: {imc:.2f} | {classificacao} | {data} UTC')


def main():
    criar_banco()
    while True:
        print('\n--- Sistema de IMC ---')
        print('1 - Calcular e salvar IMC')
        print('2 - Consultar histórico')
        print('0 - Sair')
        opcao = input('Escolha uma opção: ').strip()
        if opcao == '1':
            cadastrar()
        elif opcao == '2':
            consultar()
        elif opcao == '0':
            print('Programa encerrado.')
            break
        else:
            print('Opção inválida.')


if __name__ == '__main__':
    main()
