import sqlite3

connection = sqlite3.connect("escola.db")
cursor = connection.cursor()

# cursor.execute(
#     """
#         INSERT INTO estudantes(nome, idade)
#         VALUES (?, ?)
#     """,
#     ("Matheus", 18)
# )

cursor.execute(
    """
        INSERT INTO disciplinas (
            nome_disciplina, id_estudante
        )
        VALUES (?, ?)
    """,
    ("Matemática", 1)
)

connection.commit()

connection.close()