
import tkinter as tk
from tkinter import ttk, messagebox

from interfaz.simulador import Simulador
from interfaz.panel_tecnico import PanelTecnico


class VentanaPrincipal:

    def __init__(self, root, simulador):

        self.root = root
        self.simulador = simulador

        # Configuración de ventana
        self.root.title(
            "VENDING MACHINE - Simulador de Máquina Expendedora"
        )

        self.root.geometry("1200x800")
        self.root.minsize(950, 650)
        self.root.configure(bg="#F5F7FB")

        # Colores
        self.colores = {
            "fondo": "#F5F7FB",
            "panel": "#FFFFFF",
            "principal": "#2878E5",
            "texto": "#172B4D",
            "secundario": "#647488",
            "borde": "#DCE4EF",
            "exito": "#16A34A"
        }

        # Configuración de estilos
        self.configurar_estilos()

        # Construcción de interfaz
        self.crear_encabezado()
        self.crear_contenido()

        # Mostrar estado inicial
        self.actualizar_estado_visual(
            self.simulador.obtener_estado_actual()
        )

    def configurar_estilos(self):

        estilo = ttk.Style()

        estilo.theme_use("clam")

        estilo.configure(
            "TFrame",
            background=self.colores["fondo"]
        )

        estilo.configure(
            "Panel.TFrame",
            background=self.colores["panel"],
            relief="solid",
            borderwidth=1
        )

        estilo.configure(
            "Interior.TFrame",
            background=self.colores["panel"]
        )

        estilo.configure(
            "Titulo.TLabel",
            background=self.colores["fondo"],
            foreground=self.colores["texto"],
            font=("Segoe UI", 22, "bold")
        )

        estilo.configure(
            "Subtitulo.TLabel",
            background=self.colores["fondo"],
            foreground=self.colores["secundario"],
            font=("Segoe UI", 10)
        )

        estilo.configure(
            "TButton",
            foreground=self.colores["texto"],
            background="#E8F0FE",
            font=("Segoe UI", 10, "bold"),
            padding=(8, 6)
        )

        estilo.map(
            "TButton",
            foreground=[
                ("disabled", "#A0A0A0"),
                ("active", self.colores["principal"])
            ],
            background=[
                ("active", "#D6E7FF")
            ]
        )

        # Estilo de la tabla del historial
        estilo.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=28
        )

        estilo.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold")
        )

    def crear_encabezado(self):

        encabezado = ttk.Frame(
            self.root,
            padding=(25, 15)
        )

        encabezado.pack(fill="x")

        ttk.Label(
            encabezado,
            text="VENDING MACHINE",
            style="Titulo.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            encabezado,
            text="Simulador de Máquina Expendedora",
            style="Subtitulo.TLabel"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

    def crear_contenido(self):

        contenido = ttk.Frame(
            self.root,
            padding=(20, 5, 20, 15)
        )

        contenido.pack(
            fill="both",
            expand=True
        )

        # Distribución de columnas
        contenido.columnconfigure(0, weight=3)
        contenido.columnconfigure(1, weight=2)

        # Distribución de filas
        contenido.rowconfigure(0, weight=1)
        contenido.rowconfigure(1, weight=0)

        # Panel expendedora
        self.panel_expendedora = ttk.Frame(
            contenido,
            style="Panel.TFrame",
            padding=12
        )

        self.panel_expendedora.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 8)
        )

        # Panel usuario
        self.panel_usuario = ttk.Frame(
            contenido,
            style="Panel.TFrame",
            padding=12
        )

        self.panel_usuario.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(8, 0)
        )

        # Título de la expendedora
        ttk.Label(
            self.panel_expendedora,
            text="Máquina expendedora",
            font=("Segoe UI", 16, "bold"),
            foreground=self.colores["texto"],
            background=self.colores["panel"]
        ).pack(anchor="w")

        self.crear_productos()

        # Título del usuario
        ttk.Label(
            self.panel_usuario,
            text="Panel de usuario",
            font=("Segoe UI", 16, "bold"),
            foreground=self.colores["texto"],
            background=self.colores["panel"]
        ).pack(anchor="w")

        # Saldo disponible
        ttk.Label(
            self.panel_usuario,
            text="Saldo disponible",
            font=("Segoe UI", 12),
            foreground=self.colores["secundario"],
            background=self.colores["panel"]
        ).pack(
            anchor="w",
            pady=(12, 3)
        )

        self.etiqueta_saldo = ttk.Label(
            self.panel_usuario,
            text="$0",
            font=("Segoe UI", 32, "bold"),
            foreground=self.colores["principal"],
            background=self.colores["panel"]
        )

        self.etiqueta_saldo.pack(anchor="w")

        # Stock disponible
        self.etiqueta_stock = ttk.Label(
            self.panel_usuario,
            text="Unidades disponibles: 2",
            font=("Segoe UI", 10, "bold"),
            foreground=self.colores["exito"],
            background=self.colores["panel"]
        )

        self.etiqueta_stock.pack(
            anchor="w",
            pady=(0, 8)
        )

        # Separador
        ttk.Separator(
            self.panel_usuario,
            orient="horizontal"
        ).pack(fill="x", pady=10)

        # Sección de monedas
        ttk.Label(
            self.panel_usuario,
            text="Insertar moneda",
            font=("Segoe UI", 14, "bold"),
            foreground=self.colores["texto"],
            background=self.colores["panel"]
        ).pack(
            anchor="w",
            pady=(0, 8)
        )

        # Moneda de $1
        self.boton_moneda_1 = ttk.Button(
            self.panel_usuario,
            text="Insertar $1",
            command=lambda: self.procesar_entrada("u")
        )

        self.boton_moneda_1.pack(
            fill="x",
            pady=4
        )

        # Moneda de $2
        self.boton_moneda_2 = ttk.Button(
            self.panel_usuario,
            text="Insertar $2",
            command=lambda: self.procesar_entrada("d")
        )

        self.boton_moneda_2.pack(
            fill="x",
            pady=4
        )

        # Separador
        ttk.Separator(
            self.panel_usuario,
            orient="horizontal"
        ).pack(fill="x", pady=10)

        # Cancelar operación
        self.boton_cancelar = ttk.Button(
            self.panel_usuario,
            text="Cancelar operación",
            command=lambda: self.procesar_entrada("x")
        )

        self.boton_cancelar.pack(
            fill="x",
            pady=4
        )

        # Mensajes
        ttk.Label(
            self.panel_usuario,
            text="Mensaje de la máquina",
            font=("Segoe UI", 12, "bold"),
            foreground=self.colores["texto"],
            background=self.colores["panel"]
        ).pack(
            anchor="w",
            pady=(10, 5)
        )

        self.etiqueta_mensaje = ttk.Label(
            self.panel_usuario,
            text="Bienvenido. Inserte una moneda para comenzar.",
            font=("Segoe UI", 10),
            foreground=self.colores["secundario"],
            background=self.colores["panel"],
            wraplength=260,
            justify="left"
        )

        self.etiqueta_mensaje.pack(anchor="w")

        # Panel técnico
        self.panel_tecnico = PanelTecnico(
            contenido,
            self.colores,
            self.reponer_stock,
            self.reiniciar_maquina
        )

        self.panel_tecnico.frame.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=(10, 0)
        )

    def crear_productos(self):

        contenedor = ttk.Frame(
            self.panel_expendedora,
            style="Interior.TFrame"
        )

        contenedor.pack(
            fill="both",
            expand=True,
            pady=10
        )

        # Distribución de tarjetas
        contenedor.columnconfigure(0, weight=1)
        contenedor.columnconfigure(1, weight=1)

        contenedor.rowconfigure(0, weight=1)
        contenedor.rowconfigure(1, weight=1)

        productos = [
            ("Producto F", "$1"),
            ("Producto A", "$2"),
            ("Producto B", "$3"),
            ("Producto C", "$4")
        ]

        entradas = ["f", "a", "b", "c"]

        for i, (nombre, precio) in enumerate(productos):

            fila = i // 2
            columna = i % 2

            tarjeta = ttk.Frame(
                contenedor,
                style="Panel.TFrame",
                padding=8
            )

            tarjeta.grid(
                row=fila,
                column=columna,
                sticky="nsew",
                padx=8,
                pady=8
            )

            # Nombre
            ttk.Label(
                tarjeta,
                text=nombre,
                font=("Segoe UI", 14, "bold"),
                foreground=self.colores["texto"],
                background=self.colores["panel"]
            ).pack(pady=4)

            # Precio
            ttk.Label(
                tarjeta,
                text=precio,
                font=("Segoe UI", 18, "bold"),
                foreground=self.colores["principal"],
                background=self.colores["panel"]
            ).pack(pady=3)

            entrada_producto = entradas[i]

            # Seleccionar producto
            boton = ttk.Button(
                tarjeta,
                text="Seleccionar",
                command=lambda e=entrada_producto: (
                    self.procesar_entrada(e)
                )
            )

            boton.pack(
                fill="x",
                pady=(5, 3)
            )

    def actualizar_estado_visual(self, estado):

        # Actualizar saldo
        self.etiqueta_saldo.config(
            text=f"${estado['saldo']}"
        )

        # Actualizar stock
        self.etiqueta_stock.config(
            text=f"Unidades disponibles: {estado['stock']}"
        )

        # Color según disponibilidad
        if estado["stock"] == 0:

            self.etiqueta_stock.config(
                foreground="#DC2626"
            )

        else:

            self.etiqueta_stock.config(
                foreground=self.colores["exito"]
            )

    def procesar_entrada(self, entrada):

        try:

            resultado = self.simulador.procesar_entrada(entrada)

        except ValueError as error:

            messagebox.showerror(
                "Error de simulación",
                str(error)
            )

            return

        # Actualizar panel técnico
        self.panel_tecnico.estado_actual.config(
            text=resultado["estado_anterior"]
        )

        self.panel_tecnico.entrada.config(
            text=resultado["entrada"]
        )

        self.panel_tecnico.salida.config(
            text=resultado["salida"]
        )

        self.panel_tecnico.estado_siguiente.config(
            text=resultado["estado_siguiente"]
        )

        # Actualizar historial
        self.panel_tecnico.agregar_transicion(
            resultado
        )

        # Actualizar saldo y stock
        self.actualizar_estado_visual({
            "saldo": resultado["saldo"],
            "stock": resultado["stock"]
        })

        # Mensajes de la máquina
        mensajes = {
            "-": "Operación realizada correctamente.",
            "E": "Saldo insuficiente para comprar este producto.",
            "G": "Producto agotado. No quedan unidades disponibles.",
            "D": "Moneda rechazada. El saldo máximo permitido es $4.",

            "F": "¡Producto F entregado correctamente!",
            "A": "¡Producto A entregado correctamente!",
            "B": "¡Producto B entregado correctamente!",
            "C": "¡Producto C entregado correctamente!",

            "1": "Operación cancelada. Se devolvió $1.",
            "2": "Operación cancelada. Se devolvieron $2.",
            "3": "Operación cancelada. Se devolvieron $3.",
            "4": "Operación cancelada. Se devolvieron $4.",

            "R": "Stock repuesto correctamente."
        }

        mensaje = mensajes.get(
            resultado["salida"],
            "Operación realizada."
        )

        self.etiqueta_mensaje.config(
            text=mensaje
        )

    def reponer_stock(self):

        self.procesar_entrada("r")

    def reiniciar_maquina(self):

        respuesta = messagebox.askyesno(
            "Reiniciar máquina",
            "¿Desea reiniciar la máquina?\n\n"
            "Se restablecerán el saldo y el stock, "
            "y se limpiará el historial de la sesión."
        )

        if not respuesta:
            return

        # Reiniciar simulador
        estado = self.simulador.reiniciar()

        # Limpiar historial
        self.panel_tecnico.limpiar_historial()

        # Restablecer panel técnico
        self.panel_tecnico.estado_actual.config(
            text=estado["nombre"]
        )

        self.panel_tecnico.entrada.config(
            text="-"
        )

        self.panel_tecnico.salida.config(
            text="-"
        )

        self.panel_tecnico.estado_siguiente.config(
            text=estado["nombre"]
        )

        # Restablecer saldo y stock
        self.actualizar_estado_visual(estado)

        # Mensaje
        self.etiqueta_mensaje.config(
            text="Máquina reiniciada. Inserte una moneda para comenzar."
        )


def iniciar_aplicacion():

    root = tk.Tk()

    try:

        simulador = Simulador()

        VentanaPrincipal(
            root,
            simulador
        )

    except Exception as error:

        messagebox.showerror(
            "Error al iniciar",
            f"No se pudo iniciar la aplicación:\n\n{error}"
        )

        root.destroy()
        return

    root.mainloop()


if __name__ == "__main__":
    iniciar_aplicacion()
