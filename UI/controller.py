import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Controlla la soglia inserita e mostra:
        - Numero di filiali
        - Numero di collegamenti
        - Elenco dei collegamenti con il rispettivo importo medio
        """

        # 1. Recupero il valore inserito dall'utente
        valore = self._view.importo_medio_minimo.value

        # 2. Controllo che il campo non sia vuoto
        if valore is None or valore.strip() == "":
            self._view.show_alert("Inserire un importo medio minimo!")
            return

        # 3. Controllo che sia un numero
        try:
            threshold = float(valore.replace(",", "."))
        except ValueError:
            self._view.show_alert("Inserire un valore numerico valido!")
            return

        if threshold < 0:
            self._view.show_alert("L'importo non può essere negativo!")
            return

        # 4. Costruisco il grafo
        self._model.costruisci_grafo(threshold)

        # 5. Recupero i risultati
        num_nodi = self._model.get_num_nodes()
        num_archi = self._model.get_num_edges()
        archi = self._model.get_all_edges()

        # 6. Svuoto la lista precedente
        self._view.lista_visualizzazione.controls.clear()

        # 7. Mostro il numero di nodi e archi
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di filiali: {num_nodi}", weight=ft.FontWeight.BOLD)
        )

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di collegamenti: {num_archi}", weight=ft.FontWeight.BOLD)
        )

        self._view.lista_visualizzazione.controls.append(ft.Divider())

        # 8. Mostro tutti i collegamenti
        for filiale1, filiale2, dati in archi:
            importo_medio = dati["weight"]

            self._view.lista_visualizzazione.controls.append(
                ft.Text(
                    f"{filiale1} - {filiale2}: "
                    f"{importo_medio:.2f} €"
                )
            )

        # 9. Aggiorno l'interfaccia
        self._view.update()