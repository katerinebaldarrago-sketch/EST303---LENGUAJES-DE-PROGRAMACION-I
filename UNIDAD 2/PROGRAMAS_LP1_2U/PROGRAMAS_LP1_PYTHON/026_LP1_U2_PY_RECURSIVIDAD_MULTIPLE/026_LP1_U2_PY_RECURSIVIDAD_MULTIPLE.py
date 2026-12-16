import tkinter as tk
from tkinter import messagebox, ttk


PALETA_PASTEL_N = {
    1: ("#FFE4EC", "#D97B9B"),   # Rosa chicle pastel
    2: ("#E8F6FF", "#6BA5CC"),   # Celeste pastel
    3: ("#F3E8FF", "#9E78C9"),   # Lavanda pastel
    4: ("#FFF3D6", "#D4A34A"),   # Durazno / mantequilla pastel
    5: ("#E6F9F0", "#4FA882"),   # Menta pastel
    6: ("#FFEAD9", "#D98A54"),   # Coral suave pastel
    7: ("#ECEEFF", "#7782D1"),   # Lila azulado pastel
    8: ("#F9E6F7", "#C46EC0"),   # Orquídea pastel
    9: ("#E6FAF8", "#4AA89F"),   # Turquesa pastel
    10: ("#FFF0F6", "#D66898"),  # Fresa pastel
}


def construir_arbol_traza(n, nivel=0, padre_id=None, paso_ref=None, eventos=None, nodos=None):
    if paso_ref is None:
        paso_ref = [0]
    if eventos is None:
        eventos = []
    if nodos is None:
        nodos = []

    nodo_id = len(nodos)
    nodo = {
        "id": nodo_id,
        "n": n,
        "nivel": nivel,
        "padre": padre_id,
        "izq": None,
        "der": None,
        "valor": None,
        "estado": "pendiente",  # pendiente | activo | resuelto
        "x": 0.0,
        "y": 0.0,
    }
    nodos.append(nodo)

    paso_ref[0] += 1
    sangria = "  " * nivel
    eventos.append({
        "paso": paso_ref[0],
        "nodo_id": nodo_id,
        "llamada": f"esc({n})",
        "detalle": f"{sangria}Llamada a esc({n})",
        "explicacion": f"Se llama a esc({n}) en el nivel {nivel}.",
        "retorno": "Esperando...",
        "tipo": "call",
    })

    if n == 1:
        nodo["valor"] = 1
        paso_ref[0] += 1
        eventos.append({
            "paso": paso_ref[0],
            "nodo_id": nodo_id,
            "llamada": f"esc({n})",
            "detalle": f"{sangria}Caso base n = 1 -> 1",
            "explicacion": "Caso base: esc(1) devuelve 1.",
            "retorno": "1",
            "tipo": "base",
        })
        return 1, nodo_id

    if n == 2:
        nodo["valor"] = 2
        paso_ref[0] += 1
        eventos.append({
            "paso": paso_ref[0],
            "nodo_id": nodo_id,
            "llamada": f"esc({n})",
            "detalle": f"{sangria}Caso base n = 2 -> 2",
            "explicacion": "Caso base: esc(2) devuelve 2.",
            "retorno": "2",
            "tipo": "base",
        })
        return 2, nodo_id

    val_izq, id_izq = construir_arbol_traza(n - 1, nivel + 1, nodo_id, paso_ref, eventos, nodos)
    val_der, id_der = construir_arbol_traza(n - 2, nivel + 1, nodo_id, paso_ref, eventos, nodos)

    nodo["izq"] = id_izq
    nodo["der"] = id_der

    total = val_izq + val_der
    nodo["valor"] = total

    paso_ref[0] += 1
    eventos.append({
        "paso": paso_ref[0],
        "nodo_id": nodo_id,
        "llamada": f"esc({n})",
        "detalle": f"{sangria}esc({n - 1}) + esc({n - 2}) = {val_izq} + {val_der}",
        "explicacion": f"esc({n}) suma esc({n - 1}) [{val_izq}] + esc({n - 2}) [{val_der}] = {total}.",
        "retorno": str(total),
        "tipo": "return",
    })
    return total, nodo_id


def calcular_posiciones_separadas(nodos, sep_h=126, alto_nivel=122, margen_x=80, margen_top=64):
    """
    Asigna coordenadas x e y garantizando al menos `sep_h` píxeles entre nodos
    adyacentes en cada nivel y centrando cada nodo padre entre sus hijos.
    """
    if not nodos:
        return 860, 480

    contador_hoja = [0]

    def asignar_x_inorder(idx):
        nd = nodos[idx]
        izq = nd["izq"]
        der = nd["der"]

        if izq is not None:
            asignar_x_inorder(izq)

        if izq is None and der is None:
            nd["x"] = contador_hoja[0] * sep_h
            contador_hoja[0] += 1
        elif izq is not None and der is not None:
            nd["x"] = (nodos[izq]["x"] + nodos[der]["x"]) / 2.0
        elif izq is not None:
            nd["x"] = nodos[izq]["x"]
        else:
            nd["x"] = nodos[der]["x"]

        if der is not None:
            asignar_x_inorder(der)

    asignar_x_inorder(0)

    niveles = sorted(set(nd["nivel"] for nd in nodos))
    for niv in niveles:
        en_nivel = sorted([nd for nd in nodos if nd["nivel"] == niv], key=lambda d: d["x"])
        for i in range(1, len(en_nivel)):
            min_x = en_nivel[i - 1]["x"] + sep_h
            if en_nivel[i]["x"] < min_x:
                en_nivel[i]["x"] = min_x

    for niv in reversed(niveles):
        for nd in nodos:
            if nd["nivel"] == niv:
                izq, der = nd["izq"], nd["der"]
                if izq is not None and der is not None:
                    nd["x"] = (nodos[izq]["x"] + nodos[der]["x"]) / 2.0
                elif izq is not None:
                    nd["x"] = nodos[izq]["x"]
                elif der is not None:
                    nd["x"] = nodos[der]["x"]

    for niv in niveles:
        en_nivel = sorted([nd for nd in nodos if nd["nivel"] == niv], key=lambda d: d["x"])
        for i in range(1, len(en_nivel)):
            if en_nivel[i]["x"] - en_nivel[i - 1]["x"] < sep_h:
                en_nivel[i]["x"] = en_nivel[i - 1]["x"] + sep_h

    min_x = min(nd["x"] for nd in nodos)
    for nd in nodos:
        nd["x"] = nd["x"] - min_x + margen_x
        nd["y"] = margen_top + nd["nivel"] * alto_nivel

    max_x = max(nd["x"] for nd in nodos)
    max_y = max(nd["y"] for nd in nodos)

    ancho_total = int(max_x + margen_x + 40)
    alto_total = int(max_y + 92)
    return ancho_total, alto_total


class AppEscaleraFemenina:
    def __init__(self, root):
        self.root = root
        self.root.title("Escalera Recursiva esc(n) — Arrastrar, Zoom y Colores Pastel")
        self.root.geometry("1260x780")
        self.root.minsize(1000, 650)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#D94E86"
        self.accent_dark = "#8E2452"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.eventos = []
        self.nodos = []
        self.ancho_arbol = 860
        self.alto_arbol = 480
        self.indice_paso = -1
        self.auto_job = None
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4

        # Desplazamiento libre con el mouse (pan)
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last_x = None
        self._drag_last_y = None
        self._arrastrando = False

        self._configurar_estilos()
        self._construir_ui()
        self.generar_traza(n_inicial=6)

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Rosa.TButton",
            background=self.accent,
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 6),
            borderwidth=0,
        )
        style.map("Rosa.TButton", background=[("active", self.accent_dark)])

        style.configure(
            "Suave.TButton",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6),
            borderwidth=1,
            relief="solid",
        )
        style.map("Suave.TButton", background=[("active", "#F8CFE0")])

        style.configure(
            "Traza.Treeview",
            background="#FFFFFF",
            foreground=self.text_main,
            fieldbackground="#FFFFFF",
            rowheight=27,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="✨ Función Recursiva esc(n) — Mover, Zoom y Colores Pastel",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            header,
            text="Resultado: —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        controls.pack(fill="x")

        tk.Label(
            controls,
            text="Valor de n (1–10):",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="6")
        spin = tk.Spinbox(
            controls,
            from_=1,
            to=10,
            width=5,
            textvariable=self.var_n,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
        )
        spin.pack(side="left", padx=(8, 12))

        ttk.Button(controls, text="Generar", style="Rosa.TButton", command=self.on_generar).pack(side="left", padx=4)
        ttk.Button(controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=4)
        ttk.Button(controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=4)
        self.btn_auto = ttk.Button(controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=4)
        ttk.Button(controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=4)

        self.btn_zoom = ttk.Button(controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista_canvas)
        self.btn_zoom.pack(side="left", padx=(10, 4))

        self.lbl_paso = tk.Label(
            controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        left_card = tk.Frame(body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        body.add(left_card, stretch="always", minsize=560)

        top_left = tk.Frame(left_card, bg=self.bg_card, padx=12, pady=8)
        top_left.pack(fill="x")

        tk.Label(
            top_left,
            text="🌸 Árbol Pastel (Arrastra para mover · Rueda para zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        leyenda = tk.Frame(top_left, bg=self.bg_card)
        leyenda.pack(side="right")
        self._agregar_muestra_pastel(leyenda, 1, "n=1")
        self._agregar_muestra_pastel(leyenda, 2, "n=2")
        self._agregar_muestra_pastel(leyenda, 3, "n=3")
        self._agregar_muestra_pastel(leyenda, 4, "n=4")
        self._agregar_muestra_pastel(leyenda, 5, "n=5")
        self._agregar_muestra_pastel(leyenda, 6, "n≥6")

        canvas_wrap = tk.Frame(left_card, bg=self.bg_card)
        canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        scroll_x = ttk.Scrollbar(canvas_wrap, orient="horizontal", command=self._on_scroll_x)
        scroll_y = ttk.Scrollbar(canvas_wrap, orient="vertical", command=self._on_scroll_y)
        self.canvas.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_arbol(self._id_nodo_enfocado()))
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda e: self._aplicar_zoom(1.12, e.x, e.y))
        self.canvas.bind("<Button-5>", lambda e: self._aplicar_zoom(1 / 1.12, e.x, e.y))

        # Arrastrar con clic izquierdo o clic central
        for seq_press in ("<ButtonPress-1>", "<ButtonPress-2>"):
            self.canvas.bind(seq_press, self._on_drag_start)
        for seq_motion in ("<B1-Motion>", "<B2-Motion>"):
            self.canvas.bind(seq_motion, self._on_drag_move)
        for seq_release in ("<ButtonRelease-1>", "<ButtonRelease-2>"):
            self.canvas.bind(seq_release, self._on_drag_end)

        self.lbl_explicacion = tk.Label(
            left_card,
            text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        right_panel = tk.Frame(body, bg=self.bg_main)
        body.add(right_panel, stretch="never", minsize=400)

        reglas_card = tk.Frame(
            right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        reglas_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            reglas_card,
            text="Definición esc(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            reglas_card,
            text="• n == 1 → 1  (caso base)\n• n == 2 → 2  (caso base)\n• n > 2  → esc(n - 1) + esc(n - 2)",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        tabla_card = tk.Frame(right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        tabla_card.pack(fill="both", expand=True)

        tk.Label(
            tabla_card,
            text="📋 Tabla de Prueba de Escritorio",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        cols = ("paso", "llamada", "detalle", "retorno")
        self.tree = ttk.Treeview(tabla_card, columns=cols, show="headings", style="Traza.Treeview")
        self.tree.heading("paso", text="#")
        self.tree.heading("llamada", text="Llamada")
        self.tree.heading("detalle", text="Operación / Nivel")
        self.tree.heading("retorno", text="Retorno")

        self.tree.column("paso", width=40, anchor="center")
        self.tree.column("llamada", width=74, anchor="center")
        self.tree.column("detalle", width=195, anchor="w")
        self.tree.column("retorno", width=85, anchor="center")

        tree_scroll = ttk.Scrollbar(tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll.set)
        tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _agregar_muestra_pastel(self, parent, n_clave, texto):
        fill, border = PALETA_PASTEL_N[n_clave]
        item = tk.Frame(parent, bg=self.bg_card)
        item.pack(side="left", padx=4)
        c = tk.Canvas(item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        c.pack(side="left", padx=(0, 2))
        c.create_rectangle(1, 1, 11, 11, fill=fill, outline=border, width=1.5)
        tk.Label(item, text=texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def _on_drag_start(self, event):
        self._drag_last_x = event.x
        self._drag_last_y = event.y
        self._arrastrando = True
        self.canvas.configure(cursor="hand2")

    def _on_drag_move(self, event):
        if not self._arrastrando or self._drag_last_x is None or self._drag_last_y is None:
            return
        dx = event.x - self._drag_last_x
        dy = event.y - self._drag_last_y
        self._drag_last_x = event.x
        self._drag_last_y = event.y
        self.pan_x += dx
        self.pan_y += dy
        self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_drag_end(self, _event):
        self._arrastrando = False
        self._drag_last_x = None
        self._drag_last_y = None
        self.canvas.configure(cursor="fleur")

    def _on_scroll_x(self, *args):
        if args[0] == "moveto":
            frac = float(args[1])
            cw = max(1.0, float(self.canvas.winfo_width()))
            total_w = max(cw, self.ancho_arbol * self.zoom)
            self.pan_x = -frac * max(0.0, total_w - cw)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif args[0] == "scroll":
            paso = float(args[1]) * (90.0 if args[2] == "units" else 260.0)
            self.pan_x -= paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_scroll_y(self, *args):
        if args[0] == "moveto":
            frac = float(args[1])
            ch = max(1.0, float(self.canvas.winfo_height()))
            total_h = max(ch, self.alto_arbol * self.zoom)
            self.pan_y = -frac * max(0.0, total_h - ch)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif args[0] == "scroll":
            paso = float(args[1]) * (90.0 if args[2] == "units" else 260.0)
            self.pan_y -= paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_mousewheel(self, event):
        if event.delta > 0:
            self._aplicar_zoom(1.12, event.x, event.y)
        elif event.delta < 0:
            self._aplicar_zoom(1 / 1.12, event.x, event.y)

    def _aplicar_zoom(self, factor, cx_screen=None, cy_screen=None):
        nuevo_zoom = max(self.zoom_min, min(self.zoom_max, self.zoom * factor))
        if abs(nuevo_zoom - self.zoom) < 1e-4:
            return

        if cx_screen is not None and cy_screen is not None:
            ratio = nuevo_zoom / self.zoom
            # Ajustar pan_x / pan_y para que el punto bajo el cursor permanezca fijo
            self.pan_x = cx_screen - (cx_screen - self.pan_x) * ratio
            self.pan_y = cy_screen - (cy_screen - self.pan_y) * ratio

        self.zoom = nuevo_zoom
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def resetear_vista_canvas(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def on_generar(self):
        self._detener_auto()
        try:
            n = int(self.var_n.get())
        except ValueError:
            messagebox.showwarning("Valor inválido", "Ingresa un número entero entre 1 y 10.")
            return

        if not (1 <= n <= 10):
            messagebox.showwarning("Fuera de rango", "Ingresa un valor de n entre 1 y 10.")
            return

        self.pan_x = 0.0
        self.pan_y = 0.0
        self.generar_traza(n)

    def generar_traza(self, n_inicial):
        self.eventos = []
        self.nodos = []
        resultado_final, _ = construir_arbol_traza(n_inicial, eventos=self.eventos, nodos=self.nodos)
        self.ancho_arbol, self.alto_arbol = calcular_posiciones_separadas(self.nodos)

        self.lbl_resultado.config(text=f"Resultado esc({n_inicial}) = {resultado_final}")

        for item in self.tree.get_children():
            self.tree.delete(item)

        for ev in self.eventos:
            self.tree.insert(
                "",
                "end",
                iid=str(ev["paso"]),
                values=(ev["paso"], ev["llamada"], ev["detalle"], ev["retorno"]),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _reset_estados_nodos(self):
        for nd in self.nodos:
            nd["estado"] = "pendiente"

    def _id_nodo_enfocado(self):
        if 0 <= self.indice_paso < len(self.eventos):
            return self.eventos[self.indice_paso]["nodo_id"]
        return None

    def _actualizar_vista(self):
        self._reset_estados_nodos()

        for i in range(self.indice_paso + 1):
            ev = self.eventos[i]
            nd = self.nodos[ev["nodo_id"]]
            if ev["tipo"] in ("base", "return"):
                nd["estado"] = "resuelto"
            elif nd["estado"] != "resuelto":
                nd["estado"] = "activo"

        total_pasos = len(self.eventos)
        actual_num = self.indice_paso + 1
        self.lbl_paso.config(text=f"Paso {actual_num} / {total_pasos}")

        if 0 <= self.indice_paso < total_pasos:
            ev_actual = self.eventos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {ev_actual['paso']}: {ev_actual['explicacion']}")
            iid = str(ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_arbol(self._id_nodo_enfocado())

    def _colores_nodo_pastel(self, nd, es_enfocado):
        fill_pastel, border_pastel = PALETA_PASTEL_N.get(nd["n"], ("#FDE8EF", "#C96A92"))

        if es_enfocado:
            return fill_pastel, self.accent_dark, max(2.0, 3.5 * self.zoom)
        if nd["estado"] == "pendiente":
            return "#FFFDFE", border_pastel, max(1.0, 1.5 * self.zoom)
        return fill_pastel, border_pastel, max(1.2, 2.2 * self.zoom)

    def _dibujar_caja_nodo(self, x, y, w, h, fill, outline, width):
        r = max(4.0, 10.0 * self.zoom)
        x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
        puntos = [
            x0 + r, y0,
            x1 - r, y0,
            x1, y0,
            x1, y0 + r,
            x1, y1 - r,
            x1, y1,
            x1 - r, y1,
            x0 + r, y1,
            x0, y1,
            x0, y1 - r,
            x0, y0 + r,
            x0, y0,
        ]
        self.canvas.create_polygon(puntos, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_arbol(self, id_enfocado):
        self.canvas.delete("all")
        if not self.nodos:
            return

        z = self.zoom
        cw = max(1.0, float(self.canvas.winfo_width()))
        ch = max(1.0, float(self.canvas.winfo_height()))
        ancho_escalado = self.ancho_arbol * z
        alto_escalado = self.alto_arbol * z

        base_center_x = max(0.0, (cw - ancho_escalado) / 2.0)
        ox = base_center_x + self.pan_x
        oy = self.pan_y

        tam_nivel = max(6, int(round(8 * z)))
        niveles = sorted(set(nd["nivel"] for nd in self.nodos))
        for niv in niveles:
            y_niv = next(nd["y"] for nd in self.nodos if nd["nivel"] == niv) * z + oy
            self.canvas.create_line(
                ox + 14 * z,
                y_niv,
                ox + ancho_escalado - 14 * z,
                y_niv,
                fill="#FCEEF3",
                dash=(4, 4),
            )
            self.canvas.create_text(
                ox + 18 * z,
                y_niv - 18 * z,
                text=f"Nivel {niv}",
                anchor="w",
                fill="#C288A3",
                font=("Segoe UI", tam_nivel, "bold"),
            )

        caja_w, caja_h = 72 * z, 46 * z
        tam_titulo = max(7, int(round(9 * z)))
        tam_sub = max(6, int(round(8 * z)))
        tam_rama = max(6, int(round(8 * z)))

        for nd in self.nodos:
            px, py = nd["x"] * z + ox, nd["y"] * z + oy
            _, border_padre = PALETA_PASTEL_N.get(nd["n"], ("#FDE8EF", "#C96A92"))
            for etiqueta_rama, h_idx in (("n-1", nd["izq"]), ("n-2", nd["der"])):
                if h_idx is not None:
                    hijo = self.nodos[h_idx]
                    hx, hy = hijo["x"] * z + ox, hijo["y"] * z + oy
                    activa = hijo["estado"] != "pendiente"
                    _, border_hijo = PALETA_PASTEL_N.get(hijo["n"], ("#FDE8EF", "#C96A92"))
                    color_linea = border_hijo if activa else "#E8C8D5"
                    grosor = max(1.0, (2.4 if activa else 1.4) * z)

                    y_inicio = py + caja_h / 2
                    y_fin = hy - caja_h / 2
                    self.canvas.create_line(px, y_inicio, hx, y_fin, fill=color_linea, width=grosor)

                    mx = px + (hx - px) * 0.42 + (-18 if etiqueta_rama == "n-1" else 18) * z
                    my = y_inicio + (y_fin - y_inicio) * 0.42
                    self.canvas.create_text(
                        mx,
                        my,
                        text=etiqueta_rama,
                        fill=border_padre if activa else "#B68DA1",
                        font=("Segoe UI", tam_rama, "bold"),
                    )

        for nd in self.nodos:
            x, y = nd["x"] * z + ox, nd["y"] * z + oy
            fill_c, outline_c, grosor = self._colores_nodo_pastel(nd, nd["id"] == id_enfocado)
            self._dibujar_caja_nodo(x, y, caja_w, caja_h, fill_c, outline_c, grosor)

            self.canvas.create_text(
                x,
                y - 9 * z,
                text=f"esc({nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", tam_titulo, "bold"),
            )

            subtexto = f"= {nd['valor']}" if nd["estado"] == "resuelto" else ("base" if nd["n"] in (1, 2) else "?")
            color_sub = self.accent_dark if nd["estado"] == "resuelto" else self.text_muted
            self.canvas.create_text(
                x,
                y + 10 * z,
                text=subtexto,
                fill=color_sub,
                font=("Segoe UI", tam_sub, "bold"),
            )

        # Sincronizar barras de desplazamiento con el desplazamiento actual
        bbox = self.canvas.bbox("all")
        if bbox:
            x0, y0, x1, y1 = bbox
            pad_x = max(80.0, cw * 0.5)
            pad_y = max(80.0, ch * 0.5)
            rx0 = min(x0 - pad_x, 0.0)
            ry0 = min(y0 - pad_y, 0.0)
            rx1 = max(x1 + pad_x, cw)
            ry1 = max(y1 + pad_y, ch)
            self.canvas.configure(scrollregion=(rx0, ry0, rx1, ry1))

    def paso_siguiente(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.indice_paso += 1
            self._actualizar_vista()
        else:
            self._detener_auto()

    def paso_anterior(self):
        self._detener_auto()
        if self.indice_paso >= 0:
            self.indice_paso -= 1
            self._actualizar_vista()

    def reiniciar_pasos(self):
        self._detener_auto()
        self.indice_paso = -1
        self._actualizar_vista()

    def toggle_auto(self):
        if self.auto_job is not None:
            self._detener_auto()
        else:
            if self.indice_paso >= len(self.eventos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(650, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    root = tk.Tk()
    app = AppEscaleraFemenina(root)
    root.mainloop()
