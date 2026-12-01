from database.dao import DAO
from model.filiale import Filiale
import networkx as nx


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo inserendo tutte le Filiali
        e filtrando i collegamenti in base alla soglia.
        """

        # Recupero tutte le filiali dal DAO
        self._nodes = DAO.get_all_filiali()

        # Recupero tutti i collegamenti con importo medio
        self._edges = DAO.get_collegamenti()

        # Creo un nuovo grafo
        self.G = nx.Graph()

        # Inserisco tutti i nodi
        for row in self._nodes:
            f = Filiale(
                id=row["id"],
                codice=row["codice"],
                nome=row["nome"],
                citta=row["citta"],
                provincia=row["provincia"],
                latitudine=row["latitudine"],
                longitudine=row["longitudine"]
            )

            self.G.add_node(f)

        # Inserisco soltanto gli archi che superano la soglia
        for row in self._edges:
            if row["importo_medio"] >= threshold:

                # Recupero le filiali corrispondenti agli ID
                filiale1 = next(
                    f for f in self.G.nodes
                    if f.id == row["filiale1"]
                )

                filiale2 = next(
                    f for f in self.G.nodes
                    if f.id == row["filiale2"]
                )

                # Aggiungo l'arco con il suo peso
                self.G.add_edge(
                    filiale1,
                    filiale2,
                    weight=float(row["importo_medio"])
                )

    def get_num_edges(self):
        """
        Restituisce il numero di collegamenti del grafo.
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di filiali del grafo.
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i collegamenti con i rispettivi pesi.
        """
        return self.G.edges(data=True)
