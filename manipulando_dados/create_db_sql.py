import sqlite3

connection = sqlite3.connect("escola.db")
cursor = connection.cursor()

cursor.execute(
    """
        CREATE TABLE IF NOT EXISTS estudantes (
            id_estudante INTEGER PRIMARY KEY,
            nome TEXT,
            idade INTEGER
        )
    """
)

cursor.execute(
    """
        CREATE TABLE IF NOT EXISTS disciplinas (
            id INTEGER PRIMARY KEY,
            nome_disciplina TEXT,
            id_estudante INTEGER,
            FOREIGN KEY (id_estudante)
                REFERENCES estudantes(id_estudante)
        )               
    """
)

connection.commit()

connection.close()