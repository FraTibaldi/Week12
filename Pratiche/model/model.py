from Pratiche.database.DAO import DAO
import networkx as nx


class Model:
    def __init__(self):
        self._lista_fasi = []
        self._dizionario_fasi = {}
        self._grafo = None

    def creaGrafo(self, x):
        self._lista_fasi = DAO.getAllFasi()
        for fase in self._lista_fasi:
            self._dizionario_fasi[fase.id_fase] = fase
        print(self._lista_fasi)

        self._grafo = nx.DiGraph()
        lista_nodi = DAO.getNodi(x, self._dizionario_fasi)
        self._grafo.add_nodes_from()

