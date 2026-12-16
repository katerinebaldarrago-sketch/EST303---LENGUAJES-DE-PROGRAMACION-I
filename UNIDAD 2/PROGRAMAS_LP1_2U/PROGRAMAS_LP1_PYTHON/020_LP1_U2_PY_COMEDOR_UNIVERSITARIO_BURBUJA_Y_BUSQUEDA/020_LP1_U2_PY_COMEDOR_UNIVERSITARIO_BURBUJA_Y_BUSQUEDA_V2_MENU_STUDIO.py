
import tkinter as tk
from tkinter import ttk, messagebox

FONDO = "#FFF5FA"
ROSA = "#E6A4C4"
ROSA_OSCURO = "#C8759E"
LILA = "#C9B5E8"
MORADO = "#80618F"
TEXTO = "#59445F"
BLANCO = "#FFFFFF"
VERDE = "#A6CDBB"

platos_originales = [
    {"nombre": "Aji de gallina", "precio": 8, "unidades": 45},
    {"nombre": "Chairo", "precio": 5, "unidades": 60},
    {"nombre": "Trucha frita", "precio": 12, "unidades": 25},
    {"nombre": "Lomo saltado", "precio": 10, "unidades": 50},
    {"nombre": "Sopa de quinua", "precio": 4, "unidades": 70},
    {"nombre": "Pollo broaster", "precio": 9, "unidades": 40},
    {"nombre": "Cuy chactado", "precio": 25, "unidades": 8},
    {"nombre": "Tallarin saltado", "precio": 7, "unidades": 30}
]

for p in platos_originales:
    p["ingreso"] = p["precio"] * p["unidades"]


def clave(p):
    return (p["ingreso"], p["unidades"])


def burbuja(datos):
    lista = [p.copy() for p in datos]
    comparaciones = 0
    intercambios = 0
    pasadas = 0
    historial = []

    n = len(lista)

    for i in range(n - 1):
        bandera = False
        pasadas += 1

        for j in range(n - 1 - i):
            comparaciones += 1

            if clave(lista[j]) < clave(lista[j + 1]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambios += 1
                bandera = True

        historial.append([p["nombre"] for p in lista])

        if not bandera:
            break

    return lista, comparaciones, intercambios, pasadas, historial


ranking, _, _, _, _ = burbuja(platos_originales)

mejor_caso = [p.copy() for p in ranking]
peor_caso = [p.copy() for p in reversed(ranking)]

escenarios = {
    "Original": platos_originales,
    "Mejor caso": mejor_caso,
    "Peor caso": peor_caso
}

raiz = tk.Tk()
raiz.title("Menu Studio | Comedor Universitario")
raiz.geometry("1250x850")
raiz.minsize(1050, 750)
raiz.configure(bg=FONDO)

estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Treeview",
    background=BLANCO,
    foreground=TEXTO,
    rowheight=32,
    fieldbackground=BLANCO,
    font=("Segoe UI", 10)
)

estilo.configure(
    "Treeview.Heading",
    background=ROSA,
    foreground=TEXTO,
    font=("Segoe UI", 10, "bold")
)

estilo.map(
    "Treeview",
    background=[("selected", LILA)],
    foreground=[("selected", TEXTO)]
)

escenario_actual = "Original"
datos_actuales = []
resultado_actual = None

encabezado = tk.Frame(raiz, bg=FONDO)
encabezado.pack(fill="x", padx=25, pady=(18, 10))

tk.Label(
    encabezado,
    text="MENU STUDIO",
    font=("Segoe UI", 24, "bold"),
    bg=FONDO,
    fg=MORADO
).pack(anchor="w")

tk.Label(
    encabezado,
    text="Sistema de analisis de ingresos del comedor universitario",
    font=("Segoe UI", 11),
    bg=FONDO,
    fg=TEXTO
).pack(anchor="w")

barra = tk.Frame(raiz, bg=FONDO)
barra.pack(fill="x", padx=25, pady=8)

tk.Label(
    barra,
    text="Seleccionar escenario:",
    bg=FONDO,
    fg=TEXTO,
    font=("Segoe UI", 10, "bold")
).pack(side="left", padx=(0, 12))


def boton_estilo(texto, comando, color=ROSA):
    return tk.Button(
        barra,
        text=texto,
        command=comando,
        bg=color,
        fg=TEXTO,
        activebackground=LILA,
        activeforeground=TEXTO,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=16,
        pady=8,
        cursor="hand2"
    )


contenido = tk.Frame(raiz, bg=FONDO)
contenido.pack(fill="both", expand=True, padx=25, pady=10)

tarjetas = tk.Frame(contenido, bg=FONDO)
tarjetas.pack(fill="x", pady=8)

valores_tarjetas = {}

def crear_tarjeta(titulo, clave_tarjeta):
    tarjeta = tk.Frame(
        tarjetas,
        bg=BLANCO,
        highlightbackground=ROSA,
        highlightthickness=1
    )
    tarjeta.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        tarjeta,
        text=titulo,
        bg=BLANCO,
        fg=MORADO,
        font=("Segoe UI", 10, "bold")
    ).pack(pady=(12, 4))

    valor = tk.Label(
        tarjeta,
        text="0",
        bg=BLANCO,
        fg=ROSA_OSCURO,
        font=("Segoe UI", 19, "bold")
    )
    valor.pack(pady=(0, 12))

    valores_tarjetas[clave_tarjeta] = valor


crear_tarjeta("INGRESO TOTAL", "total")
crear_tarjeta("PROMEDIO", "promedio")
crear_tarjeta("UNIDADES VENDIDAS", "unidades")
crear_tarjeta("PLATOS SOBRE PROMEDIO", "superiores")

graficos = tk.Frame(contenido, bg=FONDO)
graficos.pack(fill="x", pady=12)

def crear_grafico(titulo):
    marco = tk.Frame(
        graficos,
        bg=BLANCO,
        highlightbackground=ROSA,
        highlightthickness=1
    )
    marco.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        marco,
        text=titulo,
        bg=BLANCO,
        fg=MORADO,
        font=("Segoe UI", 11, "bold")
    ).pack(pady=8)

    canvas = tk.Canvas(
        marco,
        bg=BLANCO,
        height=245,
        highlightthickness=0
    )
    canvas.pack(fill="both", expand=True, padx=8, pady=5)

    return canvas


grafico_ingresos = crear_grafico("INGRESOS POR PLATO (S/)")
grafico_unidades = crear_grafico("UNIDADES VENDIDAS")

def dibujar_barras(canvas, datos, campo, color, prefijo=""):
    canvas.delete("all")

    ancho = canvas.winfo_width()
    if ancho < 100:
        ancho = 520

    alto = 245
    maximo = max((p[campo] for p in datos), default=1)
    maximo = max(maximo, 1)

    for i, p in enumerate(datos):
        y = 12 + i * 29

        nombre = p["nombre"]
        valor = p[campo]

        canvas.create_text(
            5, y + 8,
            text=nombre,
            anchor="w",
            fill=TEXTO,
            font=("Segoe UI", 8)
        )

        inicio = 145
        fin = ancho - 55
        longitud = (valor / maximo) * (fin - inicio)

        canvas.create_rectangle(
            inicio, y,
            fin, y + 17,
            fill="#F5EAF1",
            outline=""
        )

        canvas.create_rectangle(
            inicio, y,
            inicio + longitud, y + 17,
            fill=color,
            outline=""
        )

        canvas.create_text(
            ancho - 43, y + 8,
            text=f"{prefijo}{valor}",
            anchor="w",
            fill=MORADO,
            font=("Segoe UI", 8, "bold")
        )


zona_inferior = tk.Frame(contenido, bg=FONDO)
zona_inferior.pack(fill="both", expand=True, pady=8)

marco_tabla = tk.Frame(
    zona_inferior,
    bg=BLANCO,
    highlightbackground=ROSA,
    highlightthickness=1
)
marco_tabla.pack(side="left", fill="both", expand=True, padx=(5, 8))

tk.Label(
    marco_tabla,
    text="RANKING DE PLATOS",
    bg=BLANCO,
    fg=MORADO,
    font=("Segoe UI", 12, "bold")
).pack(pady=10)

columnas = ("puesto", "plato", "precio", "unidades", "ingreso")

tabla = ttk.Treeview(
    marco_tabla,
    columns=columnas,
    show="headings",
    height=8
)

tabla.heading("puesto", text="Puesto")
tabla.heading("plato", text="Plato")
tabla.heading("precio", text="Precio")
tabla.heading("unidades", text="Unidades")
tabla.heading("ingreso", text="Ingreso")

tabla.column("puesto", width=55, anchor="center")
tabla.column("plato", width=155)
tabla.column("precio", width=75, anchor="center")
tabla.column("unidades", width=85, anchor="center")
tabla.column("ingreso", width=90, anchor="center")

tabla.pack(fill="both", expand=True, padx=10, pady=5)

marco_lateral = tk.Frame(
    zona_inferior,
    bg=BLANCO,
    highlightbackground=ROSA,
    highlightthickness=1,
    width=350
)
marco_lateral.pack(side="right", fill="both", padx=5)
marco_lateral.pack_propagate(False)

tk.Label(
    marco_lateral,
    text="ANALISIS DEL ALGORITMO",
    bg=BLANCO,
    fg=MORADO,
    font=("Segoe UI", 11, "bold")
).pack(pady=(12, 8))

contadores = tk.Label(
    marco_lateral,
    text="",
    bg=BLANCO,
    fg=TEXTO,
    justify="left",
    font=("Segoe UI", 10),
    padx=15
)
contadores.pack(anchor="w", pady=5)

tk.Label(
    marco_lateral,
    text="BUSQUEDA SECUENCIAL",
    bg=BLANCO,
    fg=MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 5))

entrada = tk.Entry(
    marco_lateral,
    font=("Segoe UI", 10),
    bg=FONDO,
    fg=TEXTO,
    relief="flat"
)
entrada.pack(fill="x", padx=15, ipady=7)

resultado_busqueda = tk.Label(
    marco_lateral,
    text="Escribe el nombre de un plato.",
    bg=BLANCO,
    fg=TEXTO,
    wraplength=300,
    justify="left",
    font=("Segoe UI", 9)
)
resultado_busqueda.pack(fill="x", padx=15, pady=8)


def buscar_plato():
    nombre = entrada.get().strip().lower()

    if not nombre:
        messagebox.showwarning("Busqueda", "Escribe un nombre.")
        return

    for i, p in enumerate(platos_originales):
        if p["nombre"].lower() == nombre:
            resultado_busqueda.config(
                text=f"Plato encontrado: {p['nombre']}\n"
                     f"Puesto original: {i + 1}\n"
                     f"Ingreso: S/ {p['ingreso']}",
                fg=MORADO
            )
            return

    resultado_busqueda.config(
        text="El plato no existe en la lista.",
        fg=ROSA_OSCURO
    )


tk.Button(
    marco_lateral,
    text="BUSCAR PLATO",
    command=buscar_plato,
    bg=ROSA,
    fg=TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)


def buscar_menor():
    ordenados = burbuja(platos_originales)[0]

    for i, p in enumerate(ordenados):
        if p["ingreso"] < 250:
            resultado_busqueda.config(
                text=f"Primer plato con ingreso menor a S/ 250:\n"
                     f"{p['nombre']}\n"
                     f"Ingreso: S/ {p['ingreso']}\n"
                     f"Puesto: {i + 1}",
                fg=MORADO
            )
            return


tk.Button(
    marco_lateral,
    text="BUSCAR INGRESO MENOR A S/ 250",
    command=buscar_menor,
    bg=LILA,
    fg=TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)

tk.Label(
    marco_lateral,
    text="INTERPRETACION",
    bg=BLANCO,
    fg=MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 4))

interpretacion = tk.Label(
    marco_lateral,
    text="",
    bg=BLANCO,
    fg=TEXTO,
    font=("Segoe UI", 9),
    justify="left",
    wraplength=315,
    padx=12
)
interpretacion.pack(fill="x", pady=5)


def actualizar(nombre):
    global escenario_actual, datos_actuales, resultado_actual

    escenario_actual = nombre

    if nombre == "Original":
        datos = [p.copy() for p in platos_originales]
    else:
        datos = [p.copy() for p in escenarios[nombre]]

    ordenados, comp, inter, pasadas, historial = burbuja(datos)

    datos_actuales = ordenados
    resultado_actual = (comp, inter, pasadas)

    total = sum(p["ingreso"] for p in platos_originales)
    promedio = total / len(platos_originales)
    unidades = sum(p["unidades"] for p in platos_originales)

    superiores = sum(
        1 for p in platos_originales
        if p["ingreso"] > promedio
    )

    valores_tarjetas["total"].config(text=f"S/ {total}")
    valores_tarjetas["promedio"].config(text=f"S/ {promedio:.2f}")
    valores_tarjetas["unidades"].config(text=str(unidades))
    valores_tarjetas["superiores"].config(text=str(superiores))

    for item in tabla.get_children():
        tabla.delete(item)

    for i, p in enumerate(ordenados):
        tabla.insert(
            "",
            "end",
            values=(
                i + 1,
                p["nombre"],
                f"S/ {p['precio']}",
                p["unidades"],
                f"S/ {p['ingreso']}"
            )
        )

    dibujar_barras(
        grafico_ingresos,
        ordenados,
        "ingreso",
        ROSA_OSCURO,
        "S/"
    )

    dibujar_barras(
        grafico_unidades,
        ordenados,
        "unidades",
        MORADO
    )

    contadores.config(
        text=f"Escenario: {nombre}\n\n"
             f"Comparaciones: {comp}\n"
             f"Intercambios: {inter}\n"
             f"Pasadas: {pasadas}\n\n"
             f"Orden: mayor a menor\n"
             f"Criterio: ingreso y unidades"
    )

    if nombre == "Original":
        texto = (
            "Se necesitan intercambios para ordenar los platos. "
            "El algoritmo organiza los ingresos de mayor a menor."
        )
    elif nombre == "Mejor caso":
        texto = (
            "Los platos ya están ordenados. La bandera detecta "
            "que no existen cambios y detiene el algoritmo "
            "en la primera pasada."
        )
    else:
        texto = (
            "Los platos están invertidos. El algoritmo necesita "
            "el máximo número de comparaciones e intercambios "
            "para recuperar el orden."
        )

    interpretacion.config(text=texto)

    entrada.delete(0, tk.END)
    resultado_busqueda.config(
        text="Escribe el nombre de un plato.",
        fg=TEXTO
    )


boton_estilo(
    "Original",
    lambda: actualizar("Original")
).pack(side="left", padx=4)

boton_estilo(
    "Mejor caso",
    lambda: actualizar("Mejor caso"),
    LILA
).pack(side="left", padx=4)

boton_estilo(
    "Peor caso",
    lambda: actualizar("Peor caso"),
    "#E9B6C9"
).pack(side="left", padx=4)

pie = tk.Label(
    raiz,
    text="MENU STUDIO  |  Algoritmos de ordenamiento  |  Burbuja con bandera",
    bg=FONDO,
    fg=MORADO,
    font=("Segoe UI", 9, "italic")
)
pie.pack(pady=10)

actualizar("Original")

raiz.after(
    200,
    lambda: actualizar(escenario_actual)
)

raiz.mainloop()
