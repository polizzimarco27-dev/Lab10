import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        testo = self._view.importo_medio_minimo.value


        if testo is None or testo.strip() == "":
            self._view.show_alert("Inserire un importo medio minimo")
            return

        #  (accetto anche la virgola come separatore decimale)
        try:
            soglia = float(testo.replace(",", "."))
        except ValueError:
            self._view.show_alert("L'importo inserito non è valido: inserire un numero")
            return

        self._model.costruisci_grafo(soglia)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}"))
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}"))

        for f1, f2, dati in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"[{f1} -- {f2}] -> importo medio: {dati['weight']:.2f} €"))

        self._view.update()