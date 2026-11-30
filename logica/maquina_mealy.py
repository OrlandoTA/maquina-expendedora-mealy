
class MaquinaMealy:

    def __init__(self, datos_maquina):

        self.estados = datos_maquina["estados"]
        self.transiciones = datos_maquina["transiciones"]

        self.estado_inicial = datos_maquina["estado_inicial"]
        self.estado_actual = self.estado_inicial

        self.historial = []

        # Crear tabla de transiciones
        self.tabla_transiciones = {}

        for transicion in self.transiciones:

            clave = (
                transicion["desde"],
                transicion["entrada"]
            )

            if clave in self.tabla_transiciones:
                raise ValueError(
                    f"Existe más de una transición para "
                    f"el estado {clave[0]} y la entrada {clave[1]}."
                )

            self.tabla_transiciones[clave] = transicion

    def procesar_entrada(self, entrada):

        clave = (
            self.estado_actual,
            entrada
        )

        if clave not in self.tabla_transiciones:

            raise ValueError(
                f"No existe una transición para la entrada '{entrada}' "
                f"desde el estado actual."
            )

        transicion = self.tabla_transiciones[clave]

        estado_anterior = self.estado_actual
        estado_siguiente = transicion["hacia"]
        salida = transicion["salida"]

        # Cambiar estado
        self.estado_actual = estado_siguiente

        # Registrar resultado
        resultado = {
            "paso": len(self.historial) + 1,
            "estado_anterior": estado_anterior,
            "entrada": entrada,
            "salida": salida,
            "estado_siguiente": estado_siguiente
        }

        self.historial.append(resultado)

        return resultado

    def reiniciar(self):

        self.estado_actual = self.estado_inicial
        self.historial.clear()
