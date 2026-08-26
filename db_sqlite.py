import sqlite3

# Cria/abre um arquivo de banco de dados escola.db
connection = sqlite3.connect("escola.db")

# Cria um objeto para enviar instruções ao SQL
cursor = connection.cursor()

# Cria a tabela estudantes, caso ela não exista
cursor.execute("""
CREATE TABLE IF NOT EXISTS estudantes (
    id INTEGER PRIMARY KEY,
    nome TEXT,
    idade INTEGER
)
""")

# Insere valores na tabela estudantes
# O VALUES (?, ?) -> Os sinais de parentêses impedem falhas de segurança
cursor.execute(
    "INSERT INTO estudantes (nome, idade)" \
    "VALUES (?, ?)", ("João", 20)
)

# Executa grava os comandos no banco de dados
connection.commit()

# Seleciona todos os registros da tabela de estudantes
cursor.execute("SELECT * FROM estudantes")

# Imprime todos os registros do banco de dados no terminal
print(cursor.fetchall())

# Encerra a conexão com o banco de dados
connection.close()