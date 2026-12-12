from Pratiche.database.DB_connect import DBConnect
from Pratiche.model.fase import Fase

class DAO:
    @staticmethod
    def getAllFasi():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id_fase, nome FROM fasi ORDER BY nome")
            result = []
            for row in cursor:
                fase = Fase(**row)
                result.append(Fase(**row))
            return result
        finally:
            cursor.close()
            conn.close()
    @staticmethod
    def getNodi(num_minimo_uffici, dizionario_fasi):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """"""
            cursor.execute(query, (num_minimo_uffici, ))
            result = []
            for row in cursor:
                fase = Fase(**row)
                result.append(Fase(**row))
            return result
        finally:
            cursor.close()
            conn.close()