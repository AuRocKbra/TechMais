import sqlite3

def cadastrar_produto(nome,preco):
    try:
        conexao = conectar_banco()
        criar_tabela_produto_se_nao_existir(conexao)
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO produtos (nome,preco) VALUES (?,?)",(nome,preco))
        conexao.commit()
        conexao.close()
    except Exception as e:
        print(f"Erro ao cadastrar produto: {e}")

def listar_produtos():
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM produtos")
        produtos = cursor.fetchall()
        for produto in produtos:
            print(f'Produto: {produto[0]} - {produto[1]} - R$ {produto[2]:.2f}')
        conexao.close()
    except Exception as e:
        print(f"Erro ao listar produtos: {e}")

def criar_tabela_produto_se_nao_existir(conexao):
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            NOME TEXT, 
            PRECO REAL
        )
    ''')

def conectar_banco():
    return sqlite3.connect('loja.db')

