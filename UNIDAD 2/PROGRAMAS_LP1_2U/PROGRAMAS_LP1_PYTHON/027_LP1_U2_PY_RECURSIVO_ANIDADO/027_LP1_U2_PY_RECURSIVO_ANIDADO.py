import tkinter as tk
from tkinter import messagebox, ttk


PALETA_NODOS = {
    "base": ("#E7F8F1", "#3E9E7E"),       # Menta pastel para caso base (n < 10)
    "interna": ("#F3E8FF", "#9E78C9"),    # Lavanda pastel para S(n / 10)
    "externa": ("#FFE4EC", "#D96B94"),    # Rosa pastel para S(interno + residuo)
    "raiz": ("#FFF0D9", "#D49B42"),       # Durazno pastel para llamada inicial
}


def generar_traza_s(n):
    """
    Genera los pasos de la prueba de escritorio y los nodos visuales para S(n):
      - Si n < 10: devuelve n
      - Si n >= 10: evalúa S(S(n / 10) + (n % 10))
    """
    pasos = []
    nodos = []
    contador_paso = [0]

    def recorrer(valor_n, nivel=0, padre_id=None, rol="raiz", origen_suma=""):
        contador_paso[0] += 1
        num_paso = contador_paso[0]
        nodo_id = len(nodos)

        llamada_str = f"S({valor_n})"
        if origen_suma:
            llamada_str += f" <- {origen_suma}"

        nodo = {
            "id": nodo_id,
            "n": valor_n,
            "paso_aparicion": num_paso,
            "nivel": nivel,
            "padre": padre_id,
            "hijos": [],  # lista de (etiqueta_rama, id_hijo)
            "rol": "base" if valor_n < 10 else rol,
            "resultado": None,
            "estado": "pendiente",  # pendiente | activo | resuelto
            "x": 0.0,
            "y": 0.0,
        }
        nodos.append(nodo)

        if padre_id is not None:
            nodos[padre_id]["hijos"].append((origen_suma if origen_suma else "n / 10", nodo_id))

        if valor_n < 10:
            nodo["resultado"] = valor_n
            pasos.append({
                "paso": num_paso,
                "nodo_id": nodo_id,
                "llamada": llamada_str,
                "menor_10": "Sí",
                "div_10": "—",
                "mod_10": "—",
                "que_hace": f"Devuelve {valor_n}",
                "explicacion": f"Como {valor_n} < 10, se cumple el caso base y S({valor_n}) devuelve {valor_n}.",
                "resultado": str(valor_n),
                "tipo": "base",
            })
            return valor_n, nodo_id

        cociente = valor_n // 10
        residuo = valor_n % 10
        que_hace = f"S(S({cociente}) + {residuo}) -> primero se resuelve lo de adentro: S({cociente})"

        pasos.append({
            "paso": num_paso,
            "nodo_id": nodo_id,
            "llamada": llamada_str,
            "menor_10": "No",
            "div_10": str(cociente),
            "mod_10": str(residuo),
            "que_hace": que_hace,
            "explicacion": (
                f"En S({valor_n}): {valor_n} / 10 = {cociente} y {valor_n} % 10 = {residuo}. "
                f"Primero se evalúa la llamada interna S({cociente})."
            ),
            "resultado": "Esperar",
            "tipo": "call",
        })

        # 1) Resolver llamada recursiva interna S(n / 10)
        val_interno, _ = recorrer(cociente, nivel + 1, nodo_id, rol="interna", origen_suma="")

        # 2) Resolver llamada externa S(val_interno + residuo)
        suma_externa = val_interno + residuo
        etiqueta = f"{val_interno} + {residuo}"
        val_final, _ = recorrer(suma_externa, nivel + 1, nodo_id, rol="externa", origen_suma=etiqueta)

        nodo["resultado"] = val_final
        return val_final, nodo_id

    resultado_total, _ = recorrer(n, nivel=0, padre_id=None, rol="raiz", origen_suma="")
    return resultado_total, pasos, nodos


def calcular_layout_ordenado(nodos, sep_h=150, alto_nivel=128, margen_x=90, margen_top=70):
    """
    Ordena los nodos sin encimarse: coloca hojas en orden con separación amplia
    y centra cada nodo padre entre sus hijos.
    """
    if not nodos:
        return 820, 460

    hoja_idx = [0]

    def asignar_x(idx):
        nd = nodos[idx]
        hijos_ids = [h_id for _, h_id in nd["hijos"]]

        if not hijos_ids:
            nd["x"] = hoja_idx[0] * sep_h
            hoja_idx[0] += 1
            return

        for h_id in hijos_ids:
            asignar_x(h_id)

        nd["x"] = sum(nodos[h_id]["x"] for h_id in hijos_ids) / len(hijos_ids)

    asignar_x(0)

    niveles = sorted(set(nd["nivel"] for nd in nodos))
    for niv in niveles:
        en_niv = sorted([nd for nd in nodos if nd["nivel"] == niv], key=lambda d: d["x"])
        for i in range(1, len(en_niv)):
            if en_niv[i]["x"] - en_niv[i - 1]["x"] < sep_h:
                en_niv[i]["x"] = en_niv[i - 1]["x"] + sep_h

    for niv in reversed(niveles):
        for nd in nodos:
            if nd["nivel"] == niv and nd["hijos"]:
                hijos_ids = [h_id for _, h_id in nd["hijos"]]
                nd["x"] = sum(nodos[h_id]["x"] for h_id in hijos_ids) / len(hijos_ids)

    for niv in niveles:
        en_niv = sorted([nd for nd in nodos if nd["nivel"] == niv], key=lambda d: d["x"])
        for i in range(1, len(en_niv)):
            if en_niv[i]["x"] - en_niv[i - 1]["x"] < sep_h:
                en_niv[i]["x"] = en_niv[i - 1]["x"] + sep_h

    min_x = min(nd["x"] for nd in nodos)
    for nd in nodos:
        nd["x"] = nd["x"] - min_x + margen_x
        nd["y"] = margen_top + nd["nivel"] * alto_nivel

    max_x = max(nd["x"] for nd in nodos)
    max_y = max(nd["y"] for nd in nodos)

    return int(max_x + margen_x + 40), int(max_y + 95)


class AppRecursionAnidadaS:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ Recursión Anidada S(n) — Prueba de Escritorio Interactiva")
        self.root.geometry("1320x800")
        self.root.minsize(1040, 660)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#C84B7E"
        self.accent_dark = "#7D1E48"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.pasos = []
        self.nodos = []
        self.ancho_arbol = 820
        self.alto_arbol = 460
        self.indice_paso = -1
        self.auto_job = None

        # Zoom y desplazamiento con mouse
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last = None

        self._configurar_estilos()
        self._construir_ui()
        self.cargar_numero(789)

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
            rowheight=28,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background="#B97A95",
            foreground="#FFFFFF",
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        # Encabezado
        header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🌷 Recursión Anidada S(n) — Prueba de Escritorio Detallada",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            header,
            text="Resultado S(789) = —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        # Barra de controles
        controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        controls.pack(fill="x")

        tk.Label(
            controls,
            text="Número n:",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="789")
        entry_n = tk.Entry(
            controls,
            textvariable=self.var_n,
            width=9,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
            highlightbackground="#E6B8CA",
            highlightthickness=1,
        )
        entry_n.pack(side="left", padx=(6, 8))
        entry_n.bind("<Return>", lambda _e: self.on_calcular())

        ttk.Button(controls, text="Calcular", style="Rosa.TButton", command=self.on_calcular).pack(side="left", padx=3)
        ttk.Button(controls, text="Ejemplo 789", style="Suave.TButton", command=lambda: self.cargar_numero(789)).pack(side="left", padx=3)
        ttk.Button(controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=3)
        ttk.Button(controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=3)
        self.btn_auto = ttk.Button(controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=3)
        ttk.Button(controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=3)
        self.btn_zoom = ttk.Button(controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista)
        self.btn_zoom.pack(side="left", padx=(8, 3))

        self.lbl_paso = tk.Label(
            controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        # Cuerpo principal dividido
        body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        # Izquierda: Diagrama visual de llamadas anidadas
        left_card = tk.Frame(body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        body.add(left_card, stretch="always", minsize=460)

        top_left = tk.Frame(left_card, bg=self.bg_card, padx=12, pady=8)
        top_left.pack(fill="x")

        tk.Label(
            top_left,
            text="🌸 Flujo Visual de Llamadas Anidadas (Arrastra · Zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        leyenda = tk.Frame(top_left, bg=self.bg_card)
        leyenda.pack(side="right")
        self._badge(leyenda, "raiz", "Inicial")
        self._badge(leyenda, "interna", "Interna")
        self._badge(leyenda, "externa", "Externa")
        self._badge(leyenda, "base", "Base (<10)")

        canvas_wrap = tk.Frame(left_card, bg=self.bg_card)
        canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        scroll_x = ttk.Scrollbar(canvas_wrap, orient="horizontal", command=self._scroll_x)
        scroll_y = ttk.Scrollbar(canvas_wrap, orient="vertical", command=self._scroll_y)
        self.canvas.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_diagrama())
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda e: self._aplicar_zoom(1.12, e.x, e.y))
        self.canvas.bind("<Button-5>", lambda e: self._aplicar_zoom(1 / 1.12, e.x, e.y))
        self.canvas.bind("<ButtonPress-1>", self._drag_start)
        self.canvas.bind("<B1-Motion>", self._drag_move)
        self.canvas.bind("<ButtonRelease-1>", self._drag_end)

        self.lbl_explicacion = tk.Label(
            left_card,
            text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        # Derecha: Regla matemática + Tabla de prueba de escritorio
        right_panel = tk.Frame(body, bg=self.bg_main)
        body.add(right_panel, stretch="never", minsize=560)

        regla_card = tk.Frame(
            right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        regla_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            regla_card,
            text="Definición recursiva anidada S(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            regla_card,
            text="• S(n) = n                 si n < 10\n• S(n) = S(S(n / 10) + (n % 10))   si n ≥ 10",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        tabla_card = tk.Frame(right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        tabla_card.pack(fill="both", expand=True)

        tk.Label(
            tabla_card,
            text="📋 Prueba de Escritorio (Paso a Paso)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        cols = ("paso", "llamada", "menor_10", "div_10", "mod_10", "que_hace", "resultado")
        self.tree = ttk.Treeview(tabla_card, columns=cols, show="headings", style="Traza.Treeview")

        encabezados = {
            "paso": ("Paso", 46, "center"),
            "llamada": ("Llamada", 118, "center"),
            "menor_10": ("¿n < 10?", 68, "center"),
            "div_10": ("n / 10", 60, "center"),
            "mod_10": ("n % 10", 60, "center"),
            "que_hace": ("¿Qué hace?", 255, "w"),
            "resultado": ("Resultado", 76, "center"),
        }

        for col, (texto, ancho, ancla) in encabezados.items():
            self.tree.heading(col, text=texto)
            self.tree.column(col, width=ancho, anchor=ancla)

        tree_scroll = ttk.Scrollbar(tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll.set)
        tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _badge(self, parent, rol, texto):
        fill, border = PALETA_NODOS[rol]
        item = tk.Frame(parent, bg=self.bg_card)
        item.pack(side="left", padx=4)
        c = tk.Canvas(item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        c.pack(side="left", padx=(0, 2))
        c.create_rectangle(1, 1, 11, 11, fill=fill, outline=border, width=1.5)
        tk.Label(item, text=texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def on_calcular(self):
        self._detener_auto()
        texto = self.var_n.get().strip()
        try:
            n = int(texto)
        except ValueError:
            messagebox.showwarning("Entrada inválida", "Ingresa un número entero positivo (por ejemplo, 789).")
            return

        if n < 0:
            messagebox.showwarning("Número negativo", "Ingresa un número entero mayor o igual a 0.")
            return

        self.cargar_numero(n)

    def cargar_numero(self, n):
        self.var_n.set(str(n))
        self.pan_x = 0.0
        self.pan_y = 0.0
        resultado_final, self.pasos, self.nodos = generar_traza_s(n)
        self.ancho_arbol, self.alto_arbol = calcular_layout_ordenado(self.nodos)
        self.lbl_resultado.config(text=f"Resultado S({n}) = {resultado_final}")

        for fila in self.tree.get_children():
            self.tree.delete(fila)

        for p in self.pasos:
            self.tree.insert(
                "",
                "end",
                iid=str(p["paso"]),
                values=(
                    p["paso"],
                    p["llamada"],
                    p["menor_10"],
                    p["div_10"],
                    p["mod_10"],
                    p["que_hace"],
                    p["resultado"],
                ),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _actualizar_vista(self):
        for nd in self.nodos:
            nd["estado"] = "pendiente"

        nodo_actual_id = None
        for i in range(self.indice_paso + 1):
            ev = self.pasos[i]
            nd = self.nodos[ev["nodo_id"]]
            nodo_actual_id = nd["id"]
            if ev["tipo"] == "base":
                nd["estado"] = "resuelto"
            elif nd["estado"] != "resuelto":
                nd["estado"] = "activo"

        total_pasos = len(self.pasos)
        self.lbl_paso.config(text=f"Paso {self.indice_paso + 1} / {total_pasos}")

        if 0 <= self.indice_paso < total_pasos:
            ev_actual = self.pasos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {ev_actual['paso']}: {ev_actual['explicacion']}")
            iid = str(ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_diagrama(nodo_actual_id)

    def _dibujar_caja(self, x, y, w, h, fill, outline, width):
        r = max(4.0, 10.0 * self.zoom)
        x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
        pts = [
            x0 + r, y0, x1 - r, y0, x1, y0, x1, y0 + r,
            x1, y1 - r, x1, y1, x1 - r, y1, x0 + r, y1,
            x0, y1, x0, y1 - r, x0, y0 + r, x0, y0,
        ]
        self.canvas.create_polygon(pts, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_diagrama(self, id_enfocado=None):
        self.canvas.delete("all")
        if not self.nodos:
            return

        if id_enfocado is None and 0 <= self.indice_paso < len(self.pasos):
            id_enfocado = self.pasos[self.indice_paso]["nodo_id"]

        z = self.zoom
        cw = max(1.0, float(self.canvas.winfo_width()))
        ch = max(1.0, float(self.canvas.winfo_height()))
        ancho_esc = self.ancho_arbol * z
        alto_esc = self.alto_arbol * z

        base_x = max(0.0, (cw - ancho_esc) / 2.0)
        ox = base_x + self.pan_x
        oy = self.pan_y

        caja_w, caja_h = 92 * z, 48 * z
        f_titulo = max(7, int(round(9 * z)))
        f_sub = max(6, int(round(8 * z)))
        f_rama = max(6, int(round(8 * z)))

        # Líneas de conexión y etiquetas de rama
        for nd in self.nodos:
            px, py = nd["x"] * z + ox, nd["y"] * z + oy
            for etiqueta, h_id in nd["hijos"]:
                hijo = self.nodos[h_id]
                hx, hy = hijo["x"] * z + ox, hijo["y"] * z + oy
                activa = hijo["estado"] != "pendiente"
                _, b_hijo = PALETA_NODOS.get(hijo["rol"], ("#FDE8EF", "#C84B7E"))
                color_lin = b_hijo if activa else "#E8C8D5"
                grosor = max(1.0, (2.4 if activa else 1.4) * z)

                y_ini = py + caja_h / 2
                y_fin = hy - caja_h / 2
                self.canvas.create_line(px, y_ini, hx, y_fin, fill=color_lin, width=grosor)

                mx = (px + hx) / 2.0
                my = (y_ini + y_fin) / 2.0
                self.canvas.create_text(
                    mx,
                    my,
                    text=etiqueta,
                    fill=self.accent_dark if activa else "#B58BA0",
                    font=("Segoe UI", f_rama, "bold"),
                )

        # Nodos
        for nd in self.nodos:
            x, y = nd["x"] * z + ox, nd["y"] * z + oy
            fill_c, outline_c = PALETA_NODOS.get(nd["rol"], ("#FDE8EF", "#C84B7E"))
            if nd["estado"] == "pendiente":
                fill_c = "#FFFDFE"
            grosor = max(2.0, (3.5 if nd["id"] == id_enfocado else 2.0) * z)

            self._dibujar_caja(x, y, caja_w, caja_h, fill_c, outline_c, grosor)
            self.canvas.create_text(
                x,
                y - 9 * z,
                text=f"S({nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", f_titulo, "bold"),
            )
            estado_txt = f"= {nd['resultado']}" if nd["estado"] != "pendiente" else f"paso {nd['paso_aparicion']}"
            self.canvas.create_text(
                x,
                y + 10 * z,
                text=estado_txt,
                fill=self.accent_dark if nd["estado"] != "pendiente" else self.text_muted,
                font=("Segoe UI", f_sub, "bold"),
            )

        bbox = self.canvas.bbox("all")
        if bbox:
            x0, y0, x1, y1 = bbox
            pad_x = max(80.0, cw * 0.5)
            pad_y = max(80.0, ch * 0.5)
            self.canvas.configure(
                scrollregion=(
                    min(x0 - pad_x, 0.0),
                    min(y0 - pad_y, 0.0),
                    max(x1 + pad_x, cw),
                    max(y1 + pad_y, ch),
                )
            )

    def _drag_start(self, event):
        self._drag_last = (event.x, event.y)
        self.canvas.configure(cursor="hand2")

    def _drag_move(self, event):
        if self._drag_last is None:
            return
        self.pan_x += event.x - self._drag_last[0]
        self.pan_y += event.y - self._drag_last[1]
        self._drag_last = (event.x, event.y)
        self._dibujar_diagrama()

    def _drag_end(self, _event):
        self._drag_last = None
        self.canvas.configure(cursor="fleur")

    def _scroll_x(self, *args):
        if args[0] == "moveto":
            frac = float(args[1])
            cw = max(1.0, float(self.canvas.winfo_width()))
            total_w = max(cw, self.ancho_arbol * self.zoom)
            self.pan_x = -frac * max(0.0, total_w - cw)
            self._dibujar_diagrama()
        elif args[0] == "scroll":
            self.pan_x -= float(args[1]) * (90.0 if args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _scroll_y(self, *args):
        if args[0] == "moveto":
            frac = float(args[1])
            ch = max(1.0, float(self.canvas.winfo_height()))
            total_h = max(ch, self.alto_arbol * self.zoom)
            self.pan_y = -frac * max(0.0, total_h - ch)
            self._dibujar_diagrama()
        elif args[0] == "scroll":
            self.pan_y -= float(args[1]) * (90.0 if args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _on_mousewheel(self, event):
        if event.delta > 0:
            self._aplicar_zoom(1.12, event.x, event.y)
        elif event.delta < 0:
            self._aplicar_zoom(1 / 1.12, event.x, event.y)

    def _aplicar_zoom(self, factor, cx, cy):
        nuevo = max(self.zoom_min, min(self.zoom_max, self.zoom * factor))
        if abs(nuevo - self.zoom) < 1e-4:
            return
        ratio = nuevo / self.zoom
        self.pan_x = cx - (cx - self.pan_x) * ratio
        self.pan_y = cy - (cy - self.pan_y) * ratio
        self.zoom = nuevo
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_diagrama()

    def resetear_vista(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_diagrama()

    def paso_siguiente(self):
        if self.indice_paso < len(self.pasos) - 1:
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
            if self.indice_paso >= len(self.pasos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.pasos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(700, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    root = tk.Tk()
    app = AppRecursionAnidadaS(root)
    root.mainloop()
