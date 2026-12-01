from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database."""


    def get_all_filiali():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)

        query = """
            SELECT *
            FROM filiale
        """

        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        cnx.close()

        return result

    def get_collegamenti():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)

        query = """
            SELECT
                LEAST(id_filiale_origine, id_filiale_destinazione) AS filiale1,
                GREATEST(id_filiale_origine, id_filiale_destinazione) AS filiale2,
                AVG(importo) AS importo_medio
            FROM bonifico
            GROUP BY filiale1, filiale2
        """

        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        cnx.close()

        return result