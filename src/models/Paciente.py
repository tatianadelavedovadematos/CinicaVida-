import sqlite3
from typing import List, Optional


class Paciente:
    def __init__(self, id: int, nome: str, cpf: str, idade: int, telefone: str):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.idade = idade
        self.telefone = telefone

    def __repr__(self):
        return (
            f"Paciente(id='{self.id}', nome='{self.nome}', cpf='{self.cpf}', "
            f"idade={self.idade}, telefone='{self.telefone}')"
        )

    @staticmethod
    def listar_pacientes(db_path: str) -> List["Paciente"]:
        pacientes = []

        with sqlite3.connect(db_path) as connection:
            cursor = connection.cursor()
            select_query = "SELECT id, nome, cpf, idade, telefone FROM pacientes;"
            cursor.execute(select_query)
            rows = cursor.fetchall()  # obtém todas as linhas

            for row in rows:
                id, nome, cpf, idade, telefone = row
                paciente = Paciente(id=id, nome=nome, cpf=cpf, idade=idade, telefone=telefone)
                pacientes.append(paciente)

        return pacientes

    def inserir(self, db_path: str) -> Optional[int]:
        """
        Insere este paciente no banco SQLite.

        :param db_path: caminho para o arquivo do banco SQLite.
        :return: lastrowid (ID da linha inserida) ou None em caso de erro.
        """
        try:
            with sqlite3.connect(db_path) as connection:
                cursor = connection.cursor()
                insert_query = """
                               INSERT INTO pacientes (nome, cpf, idade, telefone)
                               VALUES (?, ?, ?, ?); \
                               """
                data = (self.nome, self.cpf, self.idade, self.telefone)
                cursor.execute(insert_query, data)
                connection.commit()

                # Pega o id do registro inserido (se a tabela tiver coluna autoincrement)
                return cursor.lastrowid
        except sqlite3.Error as e:
            print("Erro ao inserir paciente:", e)
            return None

    @staticmethod
    def criar_tabela(db_path: str):
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                           CREATE TABLE IF NOT EXISTS pacientes
                           (
                               id
                               INTEGER
                               PRIMARY
                               KEY
                               AUTOINCREMENT,
                               nome
                               TEXT
                               NOT
                               NULL,
                               cpf
                               TEXT
                               NOT
                               NULL,
                               idade
                               INTEGER,
                               telefone
                               TEXT
                           );
                           """)
            conn.commit()