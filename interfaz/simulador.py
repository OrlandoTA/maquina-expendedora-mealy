
from pathlib import Path

from logica.lector_jflap import cargar_maquina
from logica.maquina_mealy import MaquinaMealy


class Simulador:

    def __init__(self):

        # Obtener la ruta del archivo JFLAP
        carpeta_proyecto = Path(__file__).resolve().parent.parent

        ruta_maquina = (
            carpeta_proyecto / "archivos" / "maquina.jff"
        )

        # Cargar máquina
        datos_maquina = cargar_maquina(ruta_maquina)

        # Crear motor
        self.maquina = MaquinaMealy(datos_maquina)

        self.estados = datos_maquina["estados"]

        self.estado_inicial = self.estados[
            self.maquina.estado_inicial
        ]

    def interpretar_estado(self, identificador):

        nombre = self.estados[identificador]

        try:
            partes = nombre.split("_")

            saldo = int(partes[0].replace("$", ""))

            stock = int(partes[1].replace("U", ""))

        except (IndexError, ValueError):
            raise ValueError(
                f"No se pudo interpretar el estado '{nombre}'. "
                "Se esperaba un formato como $0_U2."
            )

        return {
            "nombre": nombre,
            "saldo": saldo,
            "stock": stock
        }

    def obtener_estado_actual(self):

        estado = self.interpretar_estado(
            self.maquina.estado_actual
        )

        return estado

    def procesar_entrada(self, entrada):

        resultado = self.maquina.procesar_entrada(entrada)

        anterior = self.interpretar_estado(
            resultado["estado_anterior"]
        )

        siguiente = self.interpretar_estado(
            resultado["estado_siguiente"]
        )

        return {
            "paso": resultado["paso"],
            "entrada": resultado["entrada"],
            "salida": resultado["salida"],

            "estado_anterior": anterior["nombre"],
            "estado_siguiente": siguiente["nombre"],

            "saldo": siguiente["saldo"],
            "stock": siguiente["stock"]
        }

    def reiniciar(self):

        self.maquina.reiniciar()

        return self.obtener_estado_actual()
