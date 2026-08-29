import sqlite3

connection = sqlite3.connect("escola.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM estudantes")

estudantes = cursor.fetchall()

cursor.execute("SELECT * FROM disciplinas")

disciplinas = cursor.fetchall()

for estudante in estudantes:
    print(estudante)
    
for disciplina in disciplinas:
    print(disciplina)