# Máquina Expendedora - Simulador de Máquina de Mealy

Aplicación de escritorio desarrollada en **Python** con **Tkinter** que simula el funcionamiento de una máquina expendedora utilizando una **Máquina de Mealy** definida en JFLAP.

El proyecto permite interactuar con una máquina expendedora virtual, insertar monedas, seleccionar productos, consultar el saldo disponible, cancelar operaciones y administrar el stock. Cada acción genera una salida de acuerdo con las transiciones definidas en el autómata.

## Características principales

- **Interfaz gráfica:** entorno visual e interactivo desarrollado con Tkinter.
- **Simulación de una Máquina de Mealy:** utiliza un archivo `.jff` creado en JFLAP para definir los estados y las transiciones.
- **Gestión de saldo:** permite insertar monedas de $1 y $2, con un saldo máximo de $4.
- **Selección de productos:** permite comprar cuatro productos diferentes.
- **Control de stock:** administra un stock compartido de hasta dos unidades.
- **Cancelación de operaciones:** permite cancelar una compra y recuperar el saldo disponible.
- **Reposición de stock:** permite restablecer el stock de la máquina.
- **Panel técnico:** muestra el estado actual de la máquina, las entradas procesadas y las salidas generadas.
- **Historial de operaciones:** permite consultar los movimientos realizados y exportarlos a un archivo CSV.
- **Reinicio de la máquina:** permite restablecer su funcionamiento y comenzar una nueva simulación.

## Tecnologías utilizadas

- **Python:** lenguaje de programación principal.
- **Tkinter:** desarrollo de la interfaz gráfica.
- **XML (ElementTree):** lectura y procesamiento del archivo JFLAP.
- **JFLAP:** herramienta utilizada para diseñar y definir la Máquina de Mealy.

## Estructura del proyecto

```text
MaquinaExpendedora/
│
├── archivos/
│   └── maquina.jff
│
├── logica/
│   ├── lector_jflap.py
│   └── maquina_mealy.py
│
├── interfaz/
│   ├── ventana_principal.py
│   ├── simulador.py
│   └── panel_tecnico.py
│
├── main.py
├── requirements.txt
└── .gitignore
```

### Descripción de los módulos

| Archivo | Descripción |
|---|---|
| `main.py` | Punto de entrada de la aplicación. |
| `lector_jflap.py` | Lee y procesa la definición de la máquina desde el archivo JFLAP. |
| `maquina_mealy.py` | Implementa la lógica de funcionamiento de la Máquina de Mealy. |
| `simulador.py` | Conecta la lógica de la máquina con la interfaz gráfica. |
| `ventana_principal.py` | Construye la ventana principal y permite interactuar con la máquina. |
| `panel_tecnico.py` | Gestiona la información técnica, el historial y las operaciones de administración. |
| `maquina.jff` | Contiene los estados y las transiciones de la máquina expendedora. |

## Funcionamiento de la máquina

La máquina expendedora trabaja con las siguientes entradas:

| Entrada | Acción |
|---|---|
| `u` | Insertar moneda de $1. |
| `d` | Insertar moneda de $2. |
| `f` | Comprar producto F ($1). |
| `a` | Comprar producto A ($2). |
| `b` | Comprar producto B ($3). |
| `c` | Comprar producto C ($4). |
| `x` | Cancelar la operación y devolver el saldo. |
| `r` | Reponer el stock. |

Las salidas representan el resultado de cada operación:

| Salida | Significado |
|---|---|
| `-` | Operación válida sin evento adicional. |
| `E` | Saldo insuficiente. |
| `G` | Producto agotado. |
| `D` | Moneda rechazada por superar el saldo máximo. |
| `F`, `A`, `B`, `C` | Entrega del producto correspondiente. |
| `1`, `2`, `3`, `4` | Devolución del saldo al cancelar. |
| `R` | Reposición del stock. |

**Importante:** el stock es compartido entre todos los productos. Cada compra válida descuenta una unidad del stock general, independientemente del producto seleccionado.

## Requisitos

Para ejecutar el proyecto necesitás:

- Python 3.10 o superior.
- Tkinter (incluido habitualmente en las instalaciones de Python para Windows).
- Git (opcional, para clonar el repositorio).

El proyecto utiliza principalmente bibliotecas estándar de Python, por lo que no requiere instalar dependencias externas adicionales.

## Instalación y ejecución

### 1. Descargar el repositorio

Podés descargar el proyecto desde GitHub mediante el botón **Code → Download ZIP**.

También podés clonarlo utilizando Git:

```bash
git clone URL_DEL_REPOSITORIO
```

Reemplazá `URL_DEL_REPOSITORIO` por la dirección del repositorio.

### 2. Acceder a la carpeta

Abrí una terminal dentro de la carpeta del proyecto:

```bash
cd MaquinaExpendedora
```

### 3. Ejecutar la aplicación

Iniciá el simulador con:

```bash
python main.py
```

En algunos sistemas puede ser necesario utilizar:

```bash
python3 main.py
```

Una vez ejecutado el comando, se abrirá la interfaz gráfica de la máquina expendedora.

## Objetivo académico

Este proyecto fue desarrollado como una aplicación práctica para aplicar los conceptos de **Máquinas de Mealy**, autómatas finitos y procesamiento de transiciones.

Permite observar cómo una máquina de estados responde ante diferentes secuencias de entradas y cómo sus salidas dependen tanto del estado actual como de la entrada recibida.

---

**Proyecto académico - Fundamentos de Ciencia de la Computación.**