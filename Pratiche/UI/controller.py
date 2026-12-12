import flet as ft
import mysql.connector

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_analizzaProcesso(self, e):
        x = self._view.txtNumUfficiMinimo.value
        self._model.creaGrafo(x)

    def handle_fasiSuccessive(self, e):
        pass

    def handle_cercaIter(self, e):
        pass