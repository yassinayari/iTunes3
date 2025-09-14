import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._allNodi = []
        self._grafo = nx.Graph()
        self._idMapAlbum = {}

    def getAllNodi(self, durata):
        return list(DAO.getAllNodi(durata))

    def buildGraph(self, durata):
        self._allNodi = DAO.getAllNodi(durata)
        self._grafo.add_nodes_from(self._allNodi)
        self._idMapAlbum = {n.AlbumId: n for n in self._allNodi}
        self._allEdges = DAO.getAllEdges(self._idMapAlbum)
        self._grafo.add_edges_from(self._allEdges)

    def getGraphDetails(self):
        return self._grafo.number_of_nodes(), self._grafo.number_of_edges()

    def getInfoConnessa(self, a1):
        cc = nx.node_connected_component(self._grafo, a1)
        return len(cc), self.getDurataTot(cc)

    def getDurataTot(self, cc):
        return sum([n.dTot for n in cc])