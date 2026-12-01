from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def read_all_filiali():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT id, codice, nome, citta, provincia, latitudine, longitudine "
                               "FROM filiale ORDER BY id")
                result = []
                for row in cursor:
                    result.append(Filiale(**row))
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_collegamenti():

        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_1, "
                               "GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_2, "
                               "SUM(importo) AS somma_importi, "
                               "COUNT(*) AS num_bonifici "
                               "FROM bonifico "
                               "WHERE id_filiale_origine <> id_filiale_destinazione "
                               "GROUP BY id_filiale_1, id_filiale_2")
                result = []
                for row in cursor:
                    result.append(row)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()