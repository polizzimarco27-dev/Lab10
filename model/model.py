from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        # Svuoto il grafo, così posso richiamare il metodo più volte con soglie diverse
        self.G.clear()

        # Nodi: tutte le filiali, comprese quelle senza collegamenti validi
        self._nodes = DAO.read_all_filiali()
        for filiale in self._nodes:
            self.G.add_node(filiale)

        # Mappa id -> Filiale, per risalire ai nodi a partire dagli id restituiti dalla query
        mappa_filiali = {}
        for filiale in self._nodes:
            mappa_filiali[filiale.id] = filiale

        # Archi: valore del collegamento = somma degli importi / numero di bonifici
        for row in DAO.read_collegamenti():
            valore = float(row["somma_importi"]) / row["num_bonifici"]
            if valore >= threshold:
                f1 = mappa_filiali[row["id_filiale_1"]]
                f2 = mappa_filiali[row["id_filiale_2"]]
                self.G.add_edge(f1, f2, weight=valore)

        self._edges = self.G.edges(data=True)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return self.G.edges(data=True)
