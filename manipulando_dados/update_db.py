import sqlite3

connection = sqlite3.connect("escola.db")
cursor = connection.cursor()

cursor.execute(
    """
        UPDATE estudantes SET
        nome = ?,
        idade = ?
        WHERE id = ?
    """,
    ("João", 20, 1)
)

connection.commit()

connection.close()