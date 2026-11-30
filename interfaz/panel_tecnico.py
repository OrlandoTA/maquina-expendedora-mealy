
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv


class PanelTecnico:

    def __init__(self, parent, colores, al_reponer, al_reiniciar):

        self.colores = colores

        self.al_reponer = al_reponer
        self.al_reiniciar = al_reiniciar

        self.historial = []

        self.ventana_historial = None
        self.tabla_historial = None

        self.frame = ttk.Frame(
            parent,
            style="Panel.TFrame",
            padding=(12, 5)
        )

        # Encabezado
        encabezado = ttk.Frame(
            self.frame,
            style="Interior.TFrame"
        )

        encabezado.pack(
            fill="x",
            pady=(0, 5)
        )

        ttk.Label(
            encabezado,
            text="Panel técnico",
            font=("Segoe UI", 16, "bold"),
            foreground=colores["texto"],
            background=colores["panel"]
        ).pack(side="left")

        # Acciones técnicas
        ttk.Button(
            encabezado,
            text="Ver historial",
            command=self.mostrar_historial
        ).pack(side="right", padx=(5, 0))

        ttk.Button(
            encabezado,
            text="Reiniciar máquina",
            command=self.al_reiniciar
        ).pack(side="right", padx=5)

        ttk.Button(
            encabezado,
            text="Reponer stock",
            command=self.al_reponer
        ).pack(side="right", padx=5)

        # Información de la transición
        informacion = ttk.Frame(
            self.frame,
            style="Interior.TFrame"
        )

        informacion.pack(fill="x")

        self.estado_actual = self.crear_dato(
            informacion,
            "Estado anterior",
            "$0_U2",
            0
        )

        self.entrada = self.crear_dato(
            informacion,
            "Última entrada",
            "-",
            1
        )

        self.salida = self.crear_dato(
            informacion,
            "Última salida",
            "-",
            2
        )

        self.estado_siguiente = self.crear_dato(
            informacion,
            "Estado siguiente",
            "$0_U2",
            3
        )

    def crear_dato(self, parent, titulo, valor, columna):

        contenedor = ttk.Frame(
            parent,
            style="Interior.TFrame"
        )

        contenedor.grid(
            row=0,
            column=columna,
            sticky="nsew",
            padx=8
        )

        parent.columnconfigure(
            columna,
            weight=1
        )

        ttk.Label(
            contenedor,
            text=titulo,
            font=("Segoe UI", 9),
            foreground=self.colores["secundario"],
            background=self.colores["panel"]
        ).pack(anchor="w")

        etiqueta = ttk.Label(
            contenedor,
            text=valor,
            font=("Segoe UI", 15, "bold"),
            foreground=self.colores["principal"],
            background=self.colores["panel"]
        )

        etiqueta.pack(
            anchor="w",
            pady=(3, 0)
        )

        return etiqueta

    def agregar_transicion(self, resultado):

        self.historial.append(resultado)

        # Actualizar tabla si está abierta
        if (
            self.ventana_historial is not None
            and self.ventana_historial.winfo_exists()
        ):

            self.tabla_historial.insert(
                "",
                "end",
                values=(
                    resultado["paso"],
                    resultado["estado_anterior"],
                    resultado["entrada"],
                    resultado["salida"],
                    resultado["estado_siguiente"]
                )
            )

            self.tabla_historial.yview_moveto(1)

    def mostrar_historial(self):

        # Evitar ventanas duplicadas
        if (
            self.ventana_historial is not None
            and self.ventana_historial.winfo_exists()
        ):

            self.ventana_historial.lift()
            return

        self.ventana_historial = tk.Toplevel(
            self.frame
        )

        self.ventana_historial.title(
            "Historial de transiciones - Máquina de Mealy"
        )

        self.ventana_historial.geometry("950x450")
        self.ventana_historial.minsize(750, 320)

        self.ventana_historial.configure(
            bg=self.colores["fondo"]
        )

        contenedor = ttk.Frame(
            self.ventana_historial,
            padding=15
        )

        contenedor.pack(
            fill="both",
            expand=True
        )

        # Título
        ttk.Label(
            contenedor,
            text="Historial de transiciones",
            font=("Segoe UI", 16, "bold"),
            foreground=self.colores["texto"]
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        # Tabla
        tabla_frame = ttk.Frame(contenedor)

        tabla_frame.pack(
            fill="both",
            expand=True
        )

        columnas = (
            "paso",
            "anterior",
            "entrada",
            "salida",
            "siguiente"
        )

        self.tabla_historial = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings"
        )

        encabezados = {
            "paso": "Paso",
            "anterior": "Estado anterior",
            "entrada": "Entrada",
            "salida": "Salida",
            "siguiente": "Estado siguiente"
        }

        for columna, titulo in encabezados.items():

            self.tabla_historial.heading(
                columna,
                text=titulo
            )

        self.tabla_historial.column(
            "paso",
            width=60,
            anchor="center"
        )

        self.tabla_historial.column(
            "anterior",
            width=190,
            anchor="center"
        )

        self.tabla_historial.column(
            "entrada",
            width=100,
            anchor="center"
        )

        self.tabla_historial.column(
            "salida",
            width=100,
            anchor="center"
        )

        self.tabla_historial.column(
            "siguiente",
            width=190,
            anchor="center"
        )

        # Scroll vertical
        scrollbar = ttk.Scrollbar(
            tabla_frame,
            orient="vertical",
            command=self.tabla_historial.yview
        )

        self.tabla_historial.configure(
            yscrollcommand=scrollbar.set
        )

        self.tabla_historial.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # Cargar registros anteriores
        for resultado in self.historial:

            self.tabla_historial.insert(
                "",
                "end",
                values=(
                    resultado["paso"],
                    resultado["estado_anterior"],
                    resultado["entrada"],
                    resultado["salida"],
                    resultado["estado_siguiente"]
                )
            )

        # Botones inferiores
        acciones = ttk.Frame(contenedor)

        acciones.pack(
            fill="x",
            pady=(10, 0)
        )

        ttk.Button(
            acciones,
            text="Exportar a CSV",
            command=self.exportar_historial
        ).pack(side="right")

        # Cierre de ventana
        self.ventana_historial.protocol(
            "WM_DELETE_WINDOW",
            self.cerrar_historial
        )

    def exportar_historial(self):

        if not self.historial:

            messagebox.showinfo(
                "Historial vacío",
                "Todavía no hay transiciones para exportar."
            )

            return

        ruta = filedialog.asksaveasfilename(
            title="Guardar historial",
            defaultextension=".csv",
            filetypes=[
                ("Archivo CSV", "*.csv"),
                ("Todos los archivos", "*.*")
            ],
            initialfile="historial_maquina.csv"
        )

        if not ruta:
            return

        try:

            with open(
                ruta,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as archivo:

                escritor = csv.writer(
                    archivo,
                    delimiter=";"
                )

                escritor.writerow([
                    "Paso",
                    "Estado anterior",
                    "Entrada",
                    "Salida",
                    "Estado siguiente"
                ])

                for resultado in self.historial:

                    escritor.writerow([
                        resultado["paso"],
                        resultado["estado_anterior"],
                        resultado["entrada"],
                        resultado["salida"],
                        resultado["estado_siguiente"]
                    ])

            messagebox.showinfo(
                "Exportación realizada",
                "El historial se guardó correctamente."
            )

        except OSError as error:

            messagebox.showerror(
                "Error al exportar",
                f"No se pudo guardar el archivo:\n{error}"
            )

    def limpiar_historial(self):

        self.historial.clear()

        if (
            self.ventana_historial is not None
            and self.ventana_historial.winfo_exists()
        ):

            for elemento in self.tabla_historial.get_children():
                self.tabla_historial.delete(elemento)

    def cerrar_historial(self):

        self.ventana_historial.destroy()

        self.ventana_historial = None
        self.tabla_historial = None
