
import tkinter as tk
from tkinter import ttk, messagebox

# =====================================================
# CONFIGURACION GENERAL
# =====================================================

FONDO = "#FFF5FA"
BLANCO = "#FFFFFF"
ROSA = "#D98CB5"
ROSA_OSCURO = "#B96794"
LILA = "#C7A9D8"
LILA_CLARO = "#F0E5F3"
TEXTO = "#754A68"
GRIS = "#A58C9D"
VERDE = "#A8C9B5"

raiz = tk.Tk()
raiz.title("Sort Studio | Laboratorio de Ordenamiento")
raiz.geometry("1150x780")
raiz.minsize(950, 680)
raiz.configure(bg=FONDO)

datos = []
pasos = None
ejecutando = False
velocidad = 600
after_id = None

ultimo_arreglo = []
ultimos_activos = ()

# =====================================================
# FUNCIONES GENERALES
# =====================================================

def formato(a):
    return "[" + ", ".join(map(str, a)) + "]"


def evento(mensaje, a, activos=()):
    yield mensaje, a.copy(), activos


def escribir(mensaje):
    consola.config(state="normal")
    consola.insert("end", mensaje + "\n")
    consola.see("end")
    consola.config(state="disabled")


def limpiar_consola():
    consola.config(state="normal")
    consola.delete("1.0", "end")
    consola.config(state="disabled")


def cancelar_evento():
    global after_id

    if after_id is not None:
        raiz.after_cancel(after_id)
        after_id = None


# =====================================================
# 1. METODO DE SELECCION
# =====================================================

def seleccion(a):
    n = len(a)

    for i in range(n - 1):
        m = i

        yield from evento(
            f"\nPASADA {i+1}: i = {i}. "
            f"Menor inicial = {a[m]}",
            a, (m,)
        )

        for j in range(i + 1, n):

            mensaje = (
                f"j = {j}: datos[{j}] = {a[j]} "
                f"< datos[{m}] = {a[m]}?"
            )

            if a[j] < a[m]:
                m = j
                mensaje += f" SI. Nuevo menor = {a[m]}, posicion {m}"
            else:
                mensaje += " NO."

            yield from evento(mensaje, a, (j, m))

        if m != i:
            a[i], a[m] = a[m], a[i]

            yield from evento(
                f"Intercambio: datos[{i}] <-> datos[{m}]",
                a, (i, m)
            )
        else:
            yield from evento(
                "El menor ya esta en su posicion. No hay intercambio.",
                a, (i,)
            )

        yield from evento(
            "Resultado de la pasada: " + formato(a), a
        )


# =====================================================
# 2. METODO BURBUJA
# =====================================================

def burbuja(a):
    n = len(a)

    for i in range(n - 1):
        cambio = False

        yield from evento(
            f"\nPASADA {i+1}: j varia de 0 a {n-2-i}",
            a
        )

        for j in range(n - 1 - i):

            mensaje = (
                f"j = {j}: datos[{j}] = {a[j]} "
                f"> datos[{j+1}] = {a[j+1]}?"
            )

            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                cambio = True

                mensaje += (
                    " SI. Intercambio -> " + formato(a)
                )
            else:
                mensaje += " NO. No se intercambia."

            yield from evento(mensaje, a, (j, j+1))

        yield from evento(
            "Resultado de la pasada: " + formato(a), a
        )

        if not cambio:
            yield from evento(
                "No hubo intercambios. El arreglo ya esta ordenado.",
                a
            )
            break


# =====================================================
# 3. METODO DE INSERCION
# =====================================================

def insercion(a):
    n = len(a)

    for i in range(1, n):
        temp = a[i]
        j = i

        yield from evento(
            f"\nPASADA {i}: temp = {temp}, posicion = {i}",
            a, (i,)
        )

        while j > 0:

            mensaje = (
                f"datos[{j-1}] = {a[j-1]} > temp = {temp}?"
            )

            if a[j-1] > temp:
                mensaje += f" SI. Desplaza {a[j-1]} a la derecha."

                a[j] = a[j-1]

                yield from evento(
                    mensaje, a, (j-1, j)
                )

                j -= 1

                yield from evento(
                    "Estado actual: " + formato(a), a
                )

            else:
                mensaje += " NO. Se detiene el desplazamiento."

                yield from evento(
                    mensaje, a, (j-1,)
                )
                break

        a[j] = temp

        yield from evento(
            f"Se inserta {temp} en la posicion {j}",
            a, (j,)
        )

        yield from evento(
            "Resultado: " + formato(a), a
        )


# =====================================================
# 4. METODO SHELL SORT
# =====================================================

def shell(a):
    n = len(a)
    gap = n // 2
    pasada = 1

    while gap > 0:

        yield from evento(
            f"\nPASADA {pasada}: INCREMENTO (GAP) = {gap}",
            a
        )

        for i in range(gap, n):

            temp = a[i]
            j = i

            yield from evento(
                f"\ni = {i}, temp = {temp}",
                a, (i,)
            )

            while j >= gap:

                indice = j - gap

                mensaje = (
                    f"datos[{indice}] = {a[indice]} "
                    f"> temp = {temp}?"
                )

                if a[indice] > temp:

                    mensaje += (
                        f" SI. Desplaza {a[indice]} "
                        f"a la posicion {j}."
                    )

                    a[j] = a[indice]

                    yield from evento(
                        mensaje, a, (indice, j)
                    )

                    j -= gap

                    yield from evento(
                        "Estado actual: " + formato(a), a
                    )

                else:
                    mensaje += " NO."
                    yield from evento(
                        mensaje, a, (indice,)
                    )
                    break

            a[j] = temp

            yield from evento(
                f"Se inserta {temp} en la posicion {j}",
                a, (j,)
            )

        yield from evento(
            f"Resultado de la pasada {pasada}: {formato(a)}",
            a
        )

        gap //= 2
        pasada += 1


# =====================================================
# 5. METODO QUICK SORT
# =====================================================

def particion(a, inicio, fin):

    pivote = a[fin]
    i = inicio - 1

    yield from evento(
        f"\nPARTICION [{inicio}...{fin}]",
        a
    )

    yield from evento(
        f"Pivote = datos[{fin}] = {pivote}",
        a, (fin,)
    )

    for j in range(inicio, fin):

        mensaje = (
            f"j = {j}: datos[{j}] = {a[j]} "
            f"<= pivote ({pivote})?"
        )

        if a[j] <= pivote:

            i += 1

            if i != j:
                a[i], a[j] = a[j], a[i]
                mensaje += (
                    f" SI. i = {i}. Intercambio."
                )
            else:
                mensaje += (
                    f" SI. i = {i}. Sin intercambio."
                )

        else:
            mensaje += " NO."

        yield from evento(
            mensaje, a, (j, i, fin)
        )

    p = i + 1

    yield from evento(
        f"P = i + 1 = {i} + 1 = {p}",
        a, (p,)
    )

    a[p], a[fin] = a[fin], a[p]

    yield from evento(
        f"Intercambio final: datos[{p}] <-> datos[{fin}]",
        a, (p, fin)
    )

    yield from evento(
        "Resultado de la particion: " + formato(a),
        a, (p,)
    )

    return p


def quickSort(a, inicio, fin):

    if inicio < fin:

        p = yield from particion(a, inicio, fin)

        yield from evento(
            f"\nSubarreglo izquierdo: [{inicio}...{p-1}]",
            a
        )

        yield from quickSort(a, inicio, p - 1)

        yield from evento(
            f"\nSubarreglo derecho: [{p+1}...{fin}]",
            a
        )

        yield from quickSort(a, p + 1, fin)


# =====================================================
# VISUALIZACION DE BARRAS
# =====================================================

def dibujar_barras(a, activos=()):

    lienzo.delete("all")

    if not a:
        return

    ancho = lienzo.winfo_width()
    alto = lienzo.winfo_height()

    if ancho < 100:
        ancho = 600

    if alto < 100:
        alto = 250

    maximo = max(abs(x) for x in a) or 1

    espacio = ancho / len(a)
    centro = alto * 0.68

    margen = 30
    altura_maxima = alto * 0.53

    # Linea de referencia

    lienzo.create_line(
        0, centro, ancho, centro,
        fill="#E9D8E8",
        width=2
    )

    for i, valor in enumerate(a):

        x1 = i * espacio + 5
        x2 = (i + 1) * espacio - 5

        altura = (
            abs(valor) / maximo * altura_maxima
        )

        if valor >= 0:
            y1 = centro - altura
            y2 = centro
        else:
            y1 = centro
            y2 = centro + altura

        color = ROSA if i in activos else LILA

        lienzo.create_rectangle(
            x1, y1, x2, y2,
            fill=color,
            outline=""
        )

        # Valor de la barra

        lienzo.create_text(
            (x1+x2)/2,
            y1 - 12 if valor >= 0 else y2 + 12,
            text=str(valor),
            fill=TEXTO,
            font=("Arial", 10, "bold")
        )

        # Indice

        lienzo.create_text(
            (x1+x2)/2,
            alto - 15,
            text=str(i),
            fill=GRIS,
            font=("Arial", 9)
        )

    lienzo.create_text(
        10, 10,
        text="INDICES",
        anchor="nw",
        fill=GRIS,
        font=("Arial", 8, "bold")
    )


# =====================================================
# CONTROL DE LA ANIMACION
# =====================================================

def siguiente():

    global ejecutando, after_id
    global ultimo_arreglo, ultimos_activos

    after_id = None

    if not ejecutando:
        return

    try:

        mensaje, arreglo, activos = next(pasos)

        escribir(mensaje)

        ultimo_arreglo = arreglo.copy()
        ultimos_activos = activos

        dibujar_barras(arreglo, activos)

        after_id = raiz.after(
            velocidad,
            siguiente
        )

    except StopIteration:

        ejecutando = False

        ultimo_arreglo = datos.copy()
        ultimos_activos = ()

        escribir("\n" + "=" * 45)
        escribir("ORDENAMIENTO COMPLETADO")
        escribir("=" * 45)

        escribir(
            "Resultado final: " + formato(datos)
        )

        dibujar_barras(datos)

        estado.config(
            text="ORDENAMIENTO FINALIZADO",
            fg=VERDE
        )


# =====================================================
# INICIAR ORDENAMIENTO
# =====================================================

def iniciar():

    global datos, pasos, ejecutando
    global ultimo_arreglo, ultimos_activos

    if ejecutando:
        return

    cancelar_evento()

    try:

        texto = entrada.get().strip()

        if not texto:
            raise ValueError

        valores = [
            x.strip()
            for x in texto.split(",")
        ]

        if any(not x for x in valores):
            raise ValueError

        datos = [int(x) for x in valores]

        if len(datos) > 100:
            messagebox.showerror(
                "Limite excedido",
                "El maximo permitido es de 100 numeros."
            )
            return

    except ValueError:

        messagebox.showerror(
            "Error de entrada",
            "Ingresa numeros enteros separados por comas."
        )
        return

    limpiar_consola()

    ultimo_arreglo = datos.copy()
    ultimos_activos = ()

    escribir("=" * 45)
    escribir("          PRUEBA DE ESCRITORIO")
    escribir("=" * 45)

    escribir("\nDATOS GENERALES:")

    escribir(
        "Cantidad de elementos: " + str(len(datos))
    )

    escribir(
        "Indices: " + ", ".join(
            f"datos[{i}] = {x}"
            for i, x in enumerate(datos)
        )
    )

    escribir(
        "\nArreglo inicial: " + formato(datos)
    )

    metodo = opcion.get()

    if metodo == "Seleccion":
        pasos = seleccion(datos)

    elif metodo == "Burbuja":
        pasos = burbuja(datos)

    elif metodo == "Insercion":
        pasos = insercion(datos)

    elif metodo == "Shell":
        pasos = shell(datos)

    elif metodo == "Quick Sort":
        pasos = quickSort(
            datos, 0, len(datos) - 1
        )

    ejecutando = True

    estado.config(
        text="ORDENAMIENTO EN EJECUCION",
        fg=ROSA_OSCURO
    )

    siguiente()


# =====================================================
# DETENER ORDENAMIENTO
# =====================================================

def detener():

    global ejecutando

    if ejecutando:

        ejecutando = False
        cancelar_evento()

        escribir("\nPROCESO DETENIDO.")

        estado.config(
            text="PROCESO DETENIDO",
            fg=ROSA_OSCURO
        )


# =====================================================
# REINICIAR
# =====================================================

def reiniciar():

    global ejecutando, pasos
    global datos, ultimo_arreglo, ultimos_activos

    ejecutando = False

    cancelar_evento()

    pasos = None
    datos = []

    ultimo_arreglo = []
    ultimos_activos = ()

    limpiar_consola()

    dibujar_barras([])

    escribir(
        "Ingresa los datos y selecciona un metodo."
    )

    estado.config(
        text="ESPERANDO DATOS",
        fg=GRIS
    )


# =====================================================
# VELOCIDAD
# =====================================================

def cambiar_velocidad(valor):

    global velocidad

    velocidad = int(float(valor))


# =====================================================
# INTERFAZ GRAFICA
# =====================================================

# ESTILOS

estilo = ttk.Style()

estilo.theme_use("clam")

estilo.configure(
    "TRadiobutton",
    background=BLANCO,
    foreground=TEXTO,
    font=("Arial", 10),
    padding=5
)

estilo.map(
    "TRadiobutton",
    foreground=[("selected", ROSA_OSCURO)],
    background=[("active", LILA_CLARO)]
)

# ENCABEZADO

encabezado = tk.Frame(
    raiz,
    bg=FONDO
)

encabezado.pack(
    fill="x",
    pady=(18, 12)
)

tk.Label(
    encabezado,
    text="SORT STUDIO",
    bg=FONDO,
    fg=ROSA_OSCURO,
    font=("Georgia", 27, "bold")
).pack()

tk.Label(
    encabezado,
    text="Laboratorio de algoritmos de ordenamiento",
    bg=FONDO,
    fg=TEXTO,
    font=("Arial", 10)
).pack(pady=3)


# PANEL PRINCIPAL

principal = tk.Frame(
    raiz,
    bg=FONDO
)

principal.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 15)
)


# =====================================================
# MENU LATERAL
# =====================================================

izquierda = tk.Frame(
    principal,
    bg=BLANCO,
    padx=18,
    pady=16,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

izquierda.pack(
    side="left",
    fill="y",
    padx=(0, 15)
)

tk.Label(
    izquierda,
    text="METODOS",
    bg=BLANCO,
    fg=ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(5, 12))


opcion = tk.StringVar(value="Seleccion")

for nombre in [
    "Seleccion",
    "Burbuja",
    "Insercion",
    "Shell",
    "Quick Sort"
]:

    ttk.Radiobutton(
        izquierda,
        text=nombre,
        variable=opcion,
        value=nombre
    ).pack(anchor="w", pady=4)


# ENTRADA DE DATOS

tk.Label(
    izquierda,
    text="INGRESA TUS DATOS",
    bg=BLANCO,
    fg=ROSA_OSCURO,
    font=("Arial", 10, "bold")
).pack(
    anchor="w",
    pady=(25, 7)
)

entrada = tk.Entry(
    izquierda,
    width=24,
    font=("Arial", 11),
    bg=FONDO,
    fg=TEXTO,
    relief="flat",
    insertbackground=ROSA_OSCURO
)

entrada.pack(
    pady=5,
    ipady=8
)

entrada.insert(
    0,
    "64, 25, 12, 22, 11"
)

tk.Label(
    izquierda,
    text="Separados por comas",
    bg=BLANCO,
    fg=GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# BOTONES

def crear_boton(texto, color, comando, fg=BLANCO):

    return tk.Button(
        izquierda,
        text=texto,
        bg=color,
        fg=fg,
        activebackground=color,
        activeforeground=BLANCO,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Arial", 9, "bold"),
        command=comando,
        pady=10
    )


crear_boton(
    "INICIAR ORDENAMIENTO",
    ROSA,
    iniciar
).pack(
    fill="x",
    pady=(22, 7)
)

crear_boton(
    "DETENER",
    LILA,
    detener
).pack(
    fill="x",
    pady=5
)

crear_boton(
    "REINICIAR",
    "#E9D8E8",
    reiniciar,
    TEXTO
).pack(
    fill="x",
    pady=5
)


# CONTROL DE VELOCIDAD

tk.Label(
    izquierda,
    text="VELOCIDAD DE ANIMACION",
    bg=BLANCO,
    fg=ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 8)
)

escala = ttk.Scale(
    izquierda,
    from_=100,
    to=1500,
    orient="horizontal",
    command=cambiar_velocidad
)

escala.set(600)

escala.pack(
    fill="x",
    pady=5
)

tk.Label(
    izquierda,
    text="Rapida                    Lenta",
    bg=BLANCO,
    fg=GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# ESTADO

tk.Label(
    izquierda,
    text="ESTADO DEL PROCESO",
    bg=BLANCO,
    fg=ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 7)
)

estado = tk.Label(
    izquierda,
    text="ESPERANDO DATOS",
    bg=BLANCO,
    fg=GRIS,
    font=("Arial", 8, "bold")
)

estado.pack(anchor="w")


# PANEL DERECHO

derecha = tk.Frame(
    principal,
    bg=FONDO
)

derecha.pack(
    side="right",
    fill="both",
    expand=True
)


# VISUALIZACION

tk.Label(
    derecha,
    text="VISUALIZACION EN BARRAS",
    bg=FONDO,
    fg=ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(0, 8)
)


marco_grafico = tk.Frame(
    derecha,
    bg=BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

marco_grafico.pack(
    fill="x"
)

lienzo = tk.Canvas(
    marco_grafico,
    bg=BLANCO,
    height=270,
    highlightthickness=0
)

lienzo.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=8
)


# PRUEBA DE ESCRITORIO

tk.Label(
    derecha,
    text="PRUEBA DE ESCRITORIO",
    bg=FONDO,
    fg=ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(15, 8)
)


marco_consola = tk.Frame(
    derecha,
    bg=BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

marco_consola.pack(
    fill="both",
    expand=True
)

consola = tk.Text(
    marco_consola,
    bg=BLANCO,
    fg=TEXTO,
    font=("Consolas", 10),
    relief="flat",
    wrap="word",
    padx=12,
    pady=12,
    spacing1=3,
    spacing3=3,
    state="disabled"
)

barra_scroll = ttk.Scrollbar(
    marco_consola,
    orient="vertical",
    command=consola.yview
)

consola.configure(
    yscrollcommand=barra_scroll.set
)

barra_scroll.pack(
    side="right",
    fill="y"
)

consola.pack(
    side="left",
    fill="both",
    expand=True
)


# REDIBUJAR AL CAMBIAR EL TAMANO DE VENTANA

def redibujar(event):

    if ultimo_arreglo:
        dibujar_barras(
            ultimo_arreglo,
            ultimos_activos
        )


lienzo.bind(
    "<Configure>",
    redibujar
)


# MENSAJE INICIAL

escribir(
    "Ingresa los datos y selecciona un metodo."
)

raiz.after(
    200,
    lambda: dibujar_barras([])
)

# INICIAR APLICACION

raiz.mainloop()

