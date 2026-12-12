import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear() # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"Numero di nodi: {len(grafo.nodes)}, numero di archi: Numero di nodi: {len(grafo.edges)}"))

        self._view._lst_result.controls.append(ft.Text(f"Lista delle 20 collaborazioni di peso maggiore:"))
        top_collabs = self._model.getTopCollaborations()
        for collab in top_collabs:
            self._view._lst_result.controls.append(ft.Text(f"{collab}"))

        self._view.update_page()



    def handleConnectedComponent(self, e):

        if self._model._grafo is None:
            self._view.alert("Devi prima creare il grafo!!!")
            return

        testo = self._view._txtAuthorId.value
        try:
            id_autore = int(testo)
        except:
            self._view.alert("Devi inserire un intero!!!")
            return

        if id_autore not in self._model._dizionario_autori:
            self._view.alert("Devi inserire un id valido!!!")
            return

        self._model._nodo_sorgente = self._model._dizionario_autori[id_autore]

        # Usando la funzione del model che si appoggia a NetworkX
        albero = self._model.calcolaComponenteConnessa(self._model._nodo_sorgente)
        lista = albero.nodes

        # Usando la funzione del model che implemento in modo ricorsivo
        # lista = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)

        self._view._lst_result.controls.clear() # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"Numero di autori nella componente connessa: {len(lista)}"))
        self._view._lst_result.controls.append(ft.Text(f"Autori:"))

        for autore in lista:
            self._view._lst_result.controls.append(ft.Text(f"{autore}"))

        if len(lista) >= 2:
            self._view._ddLun.disabled = False
            self._view._ddLun.options = [ft.dropdown.Option(str(i)) for i in range(2, min(5, len(lista)) + 1)]
            self._view._btnSearchPath.disabled = False


        self._view.update_page()

    def handle_calcola_percorso(self, e):
        lunghezza = self._view._ddLun.value
        self._model.calcola_percorso_massimo(lunghezza)







