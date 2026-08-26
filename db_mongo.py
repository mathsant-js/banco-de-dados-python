# importando pymongo para trabalhar com o mongodb
from pymongo import MongoClient

# estabelecendo conexão com o monogodb
client = MongoClient("mongodb://localhost:27017/")

# criando documento escola
db = client["escola"]

# criando coleção estudantes
estudantes = db["estudantes"]

# inserindo valores de nome e idade
estudantes.insert_one({"nome": "João", "idade": 20})

# imprimindo o banco de dados
for estudante in estudantes.find():
    print(estudante)