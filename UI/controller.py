import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._choiceDD = None

    def handleCreaGrafo(self, e):
        durata = self._view._txtInDurata.value
        self._model.buildGraph(durata)
        n, e = self._model.getGraphDetails()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo correttamente creato."))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {n}."))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {e}."))
        self.fillDD(self._model.getAllNodi(durata))
        self._view.update_page()


    def getSelectedAlbum(self, e):
        pass

    def handleAnalisiComp(self, e):
        size, dTotCC = self._model.getInfoConnessa(self._choiceDD)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(
            f"La componente connessa che contiene {self._choiceDD} "
            f"ha {size} nodi e una durata totale di {dTotCC} minuti"))
        self._view.update_page()

    def handleGetSetAlbum(self, e):
        pass

    def fillDD(self, listOfNodes):
        listOfOptions = []
        for n in listOfNodes:
            listOfOptions.append(ft.dropdown.Option(key = n.Title,data = n, text = n.Title, on_click = self.readDD))
        self._view._ddAlbum.options = list(listOfOptions)

    def readDD(self, e):
        self._choiceDD = e.control.data

