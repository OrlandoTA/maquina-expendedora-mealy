
import xml.etree.ElementTree as ET


def cargar_maquina(ruta):

    arbol = ET.parse(ruta)
    raiz = arbol.getroot()

    # Comprobar que sea una máquina de Mealy
    tipo = (raiz.findtext("type") or "").strip().lower()

    if tipo != "mealy":
        raise ValueError(
            "El archivo JFLAP no corresponde a una máquina de Mealy."
        )

    estados = {}
    estado_inicial = None

    # Leer estados
    for estado in raiz.findall(".//state"):

        identificador = estado.get("id")
        nombre = estado.get("name")

        if identificador is None:
            raise ValueError("Se encontró un estado sin identificador.")

        if not nombre:
            nombre = f"q{identificador}"

        estados[identificador] = nombre

        if estado.find("initial") is not None:
            estado_inicial = identificador

    if not estados:
        raise ValueError("El archivo JFLAP no contiene estados.")

    if estado_inicial is None:
        raise ValueError("La máquina no tiene un estado inicial.")

    transiciones = []

    # Leer transiciones
    for transicion in raiz.findall(".//transition"):

        desde = transicion.findtext("from")
        hacia = transicion.findtext("to")
        entrada = transicion.findtext("read", default="")
        salida = transicion.findtext("transout", default="")

        entrada = (entrada or "").strip()
        salida = (salida or "").strip()

        if desde not in estados or hacia not in estados:
            raise ValueError(
                "Se encontró una transición que referencia "
                "un estado inexistente."
            )

        if not entrada:
            raise ValueError(
                "Se encontró una transición sin símbolo de entrada."
            )

        transiciones.append({
            "desde": desde,
            "entrada": entrada,
            "hacia": hacia,
            "salida": salida
        })

    if not transiciones:
        raise ValueError("La máquina no contiene transiciones.")

    return {
        "estados": estados,
        "transiciones": transiciones,
        "estado_inicial": estado_inicial
    }
