import sqlite3
from pathlib import Path

# La base de datos está junto a este archivo
database = Path(__file__).resolve().parent / "database.db"


class DB:
    def ejecutar_consulta(self, consulta, parametros=()):
        with sqlite3.connect(database) as conn:
            self.cursor = conn.cursor()
            result = self.cursor.execute(consulta, parametros)
            conn.commit()
            return result
