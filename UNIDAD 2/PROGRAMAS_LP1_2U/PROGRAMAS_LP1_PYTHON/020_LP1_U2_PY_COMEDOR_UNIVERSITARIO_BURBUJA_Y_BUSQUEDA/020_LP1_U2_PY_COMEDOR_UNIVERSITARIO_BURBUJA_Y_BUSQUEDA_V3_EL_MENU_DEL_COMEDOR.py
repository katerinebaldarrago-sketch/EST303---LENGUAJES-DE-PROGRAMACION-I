import tkinter as tk
from tkinter import ttk


def obtener_platos():
    raw = [
        (1, "Aji de gallina", 8, 45),
        (2, "Chairo", 5, 60),
        (3, "Trucha frita", 12, 25),
        (4, "Lomo saltado", 10, 50),
        (5, "Sopa de quinua", 4, 70),
        (6, "Pollo broaster", 9, 40),
        (7, "Cuy chactado", 25, 8),
        (8, "Tallarin saltado", 7, 30),
    ]
    return [
        {
            "orden": o,
            "nombre": n,
            "precio": p,
            "unidades": u,
            "ingreso": p * u,
        }
        for o, n, p, u in raw
    ]


def antes_en_ranking(a, b):
    if a["ingreso"] != b["ingreso"]:
        return a["ingreso"] > b["ingreso"]
    return a["unidades"] > b["unidades"]


def burbuja_bandera(lista_original):
    arr = [dict(x) for x in lista_original]
    n = len(arr)
    comps = 0
    inters = 0
    pasadas = 0

    for i in range(n - 1):
        pasadas += 1
        cambio = False
        for j in range(n - 1 - i):
            comps += 1
            if not antes_en_ranking(arr[j], arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                inters += 1
                cambio = True
        if not cambio:
            break

    return {
        "ordenado": arr,
        "comparaciones": comps,
        "intercambios": inters,
        "pasadas": pasadas,
    }


def buscar_nombre_secuencial(ranking, nombre):
    objetivo = nombre.strip().lower()
    for idx, plato in enumerate(ranking):
        if plato["nombre"].lower() == objetivo:
            return idx + 1, plato
    return -1, None


def buscar_primer_menor_250(ranking):
    for idx, plato in enumerate(ranking):
        if plato["ingreso"] < 250:
            return idx + 1, plato
    return -1, None


def resumen_general(platos):
    total_ing = sum(p["ingreso"] for p in platos)
    prom_ing = total_ing / len(platos)
    sobre_prom = sum(1 for p in platos if p["ingreso"] > prom_ing)
    total_uni = sum(p["unidades"] for p in platos)
    mas_vendido = max(platos, key=lambda p: p["unidades"])
    return {
        "total_ingreso": total_ing,
        "promedio": prom_ing,
        "sobre_promedio": sobre_prom,
        "total_unidades": total_uni,
        "mas_vendido": mas_vendido,
    }


class VentanaComedorFemenina:
    def __init__(self, root):
        self.root = root
        self.root.title("El Menu del Comedor Universitario")
        self.root.geometry("1120x740")
        self.root.minsize(960, 650)

        self.bg_main = "#FFF8FA"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDECEF"
        self.border_col = "#F7CFD8"
        self.text_dark = "#4A2C3A"
        self.text_muted = "#8D6A79"
        self.accent_rose = "#E76F9A"
        self.accent_rose_hover = "#D45684"
        self.accent_plum = "#9D6B9F"
        self.accent_peach = "#F4978E"

        self.root.configure(bg=self.bg_main)

        self.platos = obtener_platos()
        self.res_orig = burbuja_bandera(self.platos)
        self.ranking = self.res_orig["ordenado"]
        self.stats = resumen_general(self.platos)

        self.escenarios = {
            "Original": self.res_orig,
            "Ya ordenado": burbuja_bandera(self.ranking),
            "Invertido": burbuja_bandera(list(reversed(self.ranking))),
        }

        self.secciones = {}
        self.botones_nav = {}

        self._configurar_estilos()
        self._construir_interfaz()
        self._mostrar_seccion("ranking")

    def _configurar_estilos(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Rosa.Treeview",
            background=self.bg_card,
            foreground=self.text_dark,
            fieldbackground=self.bg_card,
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Rosa.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.text_dark,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Rosa.Treeview",
            background=[("selected", "#FAD2DC")],
            foreground=[("selected", self.text_dark)],
        )

    def _crear_boton_estilizado(self, parent, texto, comando, bg=None, fg="#FFFFFF", padx=14, pady=7, font_size=9):
        color_base = bg if bg else self.accent_rose
        return tk.Button(
            parent,
            text=texto,
            command=comando,
            bg=color_base,
            fg=fg,
            activebackground=self.accent_rose_hover,
            activeforeground="#FFFFFF",
            font=("Segoe UI", font_size, "bold"),
            relief="flat",
            bd=0,
            padx=padx,
            pady=pady,
            cursor="hand2",
        )

    def _construir_interfaz(self):
        header = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=14)
        header.pack(fill="x")

        tk.Label(
            header,
            text="El Menu del Comedor Universitario",
            font=("Segoe UI", 18, "bold"),
            fg=self.text_dark,
            bg=self.bg_main,
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Ranking con burbuja y bandera (ingreso descendente y desempate por unidades) - Busqueda secuencial",
            font=("Segoe UI", 10),
            fg=self.text_muted,
            bg=self.bg_main,
        ).pack(anchor="w", pady=(2, 0))

        self._construir_kpis()
        self._construir_barra_botones_nav()

        self.area_contenido = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=8)
        self.area_contenido.pack(fill="both", expand=True)

        self.secciones["ranking"] = self._crear_seccion_ranking(self.area_contenido)
        self.secciones["busqueda"] = self._crear_seccion_busqueda(self.area_contenido)
        self.secciones["escenarios"] = self._crear_seccion_escenarios(self.area_contenido)
        self.secciones["interpretacion"] = self._crear_seccion_interpretacion(self.area_contenido)

    def _construir_kpis(self):
        kpis = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=4)
        kpis.pack(fill="x")

        items = [
            ("INGRESO TOTAL", f"S/ {self.stats['total_ingreso']}", "#D84A7E"),
            ("PROMEDIO", f"S/ {self.stats['promedio']:.2f}", "#8E5B94"),
            ("SOBRE PROMEDIO", f"{self.stats['sobre_promedio']} platos", "#C8647B"),
            ("UNIDADES TOTALES", f"{self.stats['total_unidades']} u.", "#D97757"),
            ("MAS VENDIDO", f"{self.stats['mas_vendido']['nombre']} ({self.stats['mas_vendido']['unidades']})", "#B5527C"),
        ]

        for idx, (titulo, valor, col) in enumerate(items):
            card = tk.Frame(
                kpis,
                bg=self.bg_card,
                padx=14,
                pady=10,
                highlightbackground=self.border_col,
                highlightthickness=1,
            )
            card.grid(row=0, column=idx, padx=(0, 10 if idx < len(items) - 1 else 0), sticky="nsew")
            kpis.columnconfigure(idx, weight=1)

            tk.Label(card, text=titulo, font=("Segoe UI", 8, "bold"), fg=self.text_muted, bg=self.bg_card).pack(anchor="w")
            tk.Label(card, text=valor, font=("Segoe UI", 11, "bold"), fg=col, bg=self.bg_card).pack(anchor="w", pady=(3, 0))

    def _construir_barra_botones_nav(self):
        barra = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=6)
        barra.pack(fill="x", pady=(6, 2))

        menu_items = [
            ("ranking", "1-3. Ranking y Barras"),
            ("busqueda", "4. Busqueda Secuencial"),
            ("escenarios", "5. Escenarios y Metricas"),
            ("interpretacion", "6. Interpretacion"),
        ]

        for clave, etiqueta in menu_items:
            btn = self._crear_boton_estilizado(
                barra,
                etiqueta,
                lambda k=clave: self._mostrar_seccion(k),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=16,
                pady=8,
                font_size=10,
            )
            btn.pack(side="left", padx=(0, 8))
            self.botones_nav[clave] = btn

    def _mostrar_seccion(self, clave_activa):
        for clave, frame in self.secciones.items():
            frame.pack_forget()
            btn = self.botones_nav[clave]
            if clave == clave_activa:
                btn.config(bg=self.accent_rose, fg="#FFFFFF")
            else:
                btn.config(bg=self.bg_soft, fg=self.text_dark)
        self.secciones[clave_activa].pack(fill="both", expand=True)

    def _crear_seccion_ranking(self, parent):
        frame = tk.Frame(parent, bg=self.bg_main)

        izq = tk.Frame(
            frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        izq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        der = tk.Frame(
            frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        der.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            izq,
            text="Ranking Ordenado de Platos",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        cols = ("puesto", "plato", "precio", "unidades", "ingreso")
        tree = ttk.Treeview(izq, columns=cols, show="headings", height=9, style="Rosa.Treeview")
        for c, txt, w in [
            ("puesto", "#", 45),
            ("plato", "Plato", 155),
            ("precio", "Precio", 65),
            ("unidades", "Unid.", 65),
            ("ingreso", "Ingreso", 80),
        ]:
            tree.heading(c, text=txt)
            tree.column(c, width=w, anchor="center" if c != "plato" else "w")

        for idx, p in enumerate(self.ranking):
            tree.insert(
                "",
                "end",
                values=(idx + 1, p["nombre"], f"S/ {p['precio']}", p["unidades"], f"S/ {p['ingreso']}"),
            )
        tree.pack(fill="both", expand=True)

        tk.Label(
            der,
            text="Barras de Ingreso por Plato (S/)",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        tk.Label(
            der,
            text=f"Linea punteada: Promedio semanal (S/ {self.stats['promedio']:.2f})",
            font=("Segoe UI", 9),
            fg=self.text_muted,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        canvas = tk.Canvas(der, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        canvas.pack(fill="both", expand=True)

        paleta = ["#F48FB1", "#CE93D8", "#F48FB1", "#FFAB91", "#F48FB1", "#CE93D8", "#FFAB91", "#F48FB1"]
        max_ing = max(p["ingreso"] for p in self.ranking)
        prom = self.stats["promedio"]

        def dibujar_barras(event=None):
            canvas.delete("all")
            w = canvas.winfo_width()
            h = canvas.winfo_height()
            if w < 120 or h < 120:
                return

            izq_m = 130
            der_m = 62
            sup_m = 14
            inf_m = 26
            area_w = max(40, w - izq_m - der_m)
            area_h = max(40, h - sup_m - inf_m)
            paso = area_h / len(self.ranking)
            alto_b = max(12, paso * 0.62)

            for i, p in enumerate(self.ranking):
                yc = sup_m + paso * i + paso / 2
                largo = (p["ingreso"] / max_ing) * area_w
                canvas.create_text(
                    izq_m - 8,
                    yc,
                    text=f"{i + 1}. {p['nombre']}",
                    anchor="e",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold" if p["ingreso"] > prom else "normal"),
                )
                canvas.create_rectangle(izq_m, yc - alto_b / 2, izq_m + area_w, yc + alto_b / 2, fill="#FCE4EC", outline="")
                canvas.create_rectangle(izq_m, yc - alto_b / 2, izq_m + largo, yc + alto_b / 2, fill=paleta[i % len(paleta)], outline="")
                canvas.create_text(
                    izq_m + largo + 7,
                    yc,
                    text=f"S/ {p['ingreso']}",
                    anchor="w",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold"),
                )

            x_prom = izq_m + (prom / max_ing) * area_w
            canvas.create_line(x_prom, sup_m - 4, x_prom, h - inf_m + 4, fill=self.accent_plum, dash=(5, 3), width=2)
            canvas.create_text(
                x_prom,
                h - inf_m + 14,
                text=f"Prom S/ {prom:.1f}",
                fill=self.accent_plum,
                font=("Segoe UI", 8, "bold"),
            )

        canvas.bind("<Configure>", dibujar_barras)
        return frame

    def _crear_seccion_busqueda(self, parent):
        frame = tk.Frame(parent, bg=self.bg_main)

        card1 = tk.Frame(
            frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        card1.pack(fill="x", pady=(0, 12))

        tk.Label(
            card1,
            text="4(a). Busqueda secuencial por nombre en el ranking",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        fila = tk.Frame(card1, bg=self.bg_card)
        fila.pack(fill="x", pady=10)

        entrada = tk.Entry(
            fila,
            font=("Segoe UI", 10),
            bg="#FFFBFD",
            fg=self.text_dark,
            insertbackground=self.accent_rose,
            highlightbackground=self.border_col,
            highlightthickness=1,
            relief="flat",
            width=28,
        )
        entrada.insert(0, "Trucha frita")
        entrada.pack(side="left", padx=(0, 10), ipady=5)

        res_lbl = tk.Label(card1, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        res_lbl.pack(anchor="w")

        def ejecutar_busqueda(texto=None):
            nombre = texto if texto is not None else entrada.get()
            entrada.delete(0, "end")
            entrada.insert(0, nombre)
            puesto, plato = buscar_nombre_secuencial(self.ranking, nombre)
            if plato:
                res_lbl.config(
                    text=f"Encontrado: '{plato['nombre']}' esta en el puesto #{puesto} (Ingreso: S/ {plato['ingreso']}, {plato['unidades']} u.)",
                    fg="#B83B6F",
                )
            else:
                res_lbl.config(
                    text=f"'{nombre.strip()}' no figura en el ranking (resultado: -1).",
                    fg=self.accent_plum,
                )

        self._crear_boton_estilizado(fila, "Buscar", lambda: ejecutar_busqueda(), bg=self.accent_rose).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(fila, "Existe: Trucha frita", lambda: ejecutar_busqueda("Trucha frita"), bg=self.accent_plum).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(fila, "No existe: Arroz con pollo", lambda: ejecutar_busqueda("Arroz con pollo"), bg=self.accent_peach).pack(side="left")

        ejecutar_busqueda("Trucha frita")

        card2 = tk.Frame(
            frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        card2.pack(fill="x")

        tk.Label(
            card2,
            text="4(b). Primer plato del ranking con ingreso menor a S/ 250",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        p_250, pl_250 = buscar_primer_menor_250(self.ranking)
        if pl_250:
            txt_250 = f"Puesto #{p_250}: {pl_250['nombre']} con ingreso S/ {pl_250['ingreso']} ({pl_250['unidades']} unidades)"
        else:
            txt_250 = "Ningun plato tiene ingreso menor a S/ 250."

        tk.Label(card2, text=txt_250, font=("Segoe UI", 10, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(8, 0))

        return frame

    def _crear_seccion_escenarios(self, parent):
        frame = tk.Frame(parent, bg=self.bg_main)

        panel_btns = tk.Frame(
            frame,
            bg=self.bg_card,
            padx=18,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        panel_btns.pack(fill="x", pady=(0, 10))

        tk.Label(
            panel_btns,
            text="5. Elige un escenario para ver el trabajo de Burbuja con Bandera",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        fila_btns = tk.Frame(panel_btns, bg=self.bg_card)
        fila_btns.pack(anchor="w")

        lbl_metricas = tk.Label(panel_btns, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        lbl_metricas.pack(anchor="w", pady=(10, 0))

        cuerpo = tk.Frame(frame, bg=self.bg_main)
        cuerpo.pack(fill="both", expand=True)

        caja_barras = tk.Frame(
            cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        caja_barras.pack(side="left", fill="both", expand=True, padx=(0, 8))

        caja_lista = tk.Frame(
            cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        caja_lista.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(caja_barras, text="Barras de Pasadas, Comparaciones e Intercambios", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        canvas_m = tk.Canvas(caja_barras, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        canvas_m.pack(fill="both", expand=True)

        tk.Label(caja_lista, text="Orden Resultante del Escenario", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        listbox = tk.Listbox(
            caja_lista,
            bg="#FFFBFD",
            fg=self.text_dark,
            selectbackground="#FAD2DC",
            selectforeground=self.text_dark,
            font=("Segoe UI", 10),
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.border_col,
        )
        listbox.pack(fill="both", expand=True)

        botones_esc = {}

        def dibujar_metricas(event=None):
            canvas_m.delete("all")
            w = canvas_m.winfo_width()
            h = canvas_m.winfo_height()
            if w < 120 or h < 120:
                return

            m_izq, m_der, m_sup, m_inf = 135, 50, 14, 18
            aw = max(40, w - m_izq - m_der)
            ah = max(40, h - m_sup - m_inf)

            filas = []
            for nom, d in self.escenarios.items():
                filas.append((f"{nom} - Pasadas", d["pasadas"], "#F48FB1"))
                filas.append((f"{nom} - Comps", d["comparaciones"], "#CE93D8"))
                filas.append((f"{nom} - Interc", d["intercambios"], "#FFAB91"))

            max_v = max(v for _, v, _ in filas) or 1
            paso = ah / len(filas)
            alto = max(10, paso * 0.62)

            for i, (etq, val, col) in enumerate(filas):
                yc = m_sup + paso * i + paso / 2
                largo = (val / max_v) * aw
                canvas_m.create_text(m_izq - 8, yc, text=etq, anchor="e", fill=self.text_dark, font=("Segoe UI", 8, "bold"))
                canvas_m.create_rectangle(m_izq, yc - alto / 2, m_izq + aw, yc + alto / 2, fill="#FCE4EC", outline="")
                canvas_m.create_rectangle(m_izq, yc - alto / 2, m_izq + largo, yc + alto / 2, fill=col, outline="")
                canvas_m.create_text(m_izq + largo + 6, yc, text=str(val), anchor="w", fill=self.text_dark, font=("Segoe UI", 8, "bold"))

        def seleccionar_escenario(nombre_esc):
            for k, b in botones_esc.items():
                if k == nombre_esc:
                    b.config(bg=self.accent_rose, fg="#FFFFFF")
                else:
                    b.config(bg=self.bg_soft, fg=self.text_dark)

            d = self.escenarios[nombre_esc]
            lbl_metricas.config(
                text=f"{nombre_esc}  ->  Pasadas: {d['pasadas']}   |   Comparaciones: {d['comparaciones']}   |   Intercambios: {d['intercambios']}"
            )
            listbox.delete(0, "end")
            for idx, p in enumerate(d["ordenado"]):
                listbox.insert("end", f"  #{idx + 1}   {p['nombre']}   -   S/ {p['ingreso']}   ({p['unidades']} u.)")
            dibujar_metricas()

        for nombre_esc in self.escenarios:
            b = self._crear_boton_estilizado(
                fila_btns,
                nombre_esc,
                lambda n=nombre_esc: seleccionar_escenario(n),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=14,
                pady=6,
            )
            b.pack(side="left", padx=(0, 8))
            botones_esc[nombre_esc] = b

        canvas_m.bind("<Configure>", dibujar_metricas)
        seleccionar_escenario("Original")

        return frame

    def _crear_seccion_interpretacion(self, parent):
        frame = tk.Frame(parent, bg=self.bg_main)

        card = tk.Frame(
            frame,
            bg=self.bg_card,
            padx=22,
            pady=20,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        card.pack(fill="both", expand=True)

        tk.Label(
            card,
            text="6. Interpretacion de Resultados",
            font=("Segoe UI", 13, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 12))

        puntos = [
            (
                "Rentabilidad vs. unidades vendidas:",
                "Sopa de quinua es el plato mas vendido (70 unidades), pero genera S/ 280. En cambio, Lomo saltado lidera en ingresos con S/ 500 (50 unidades), confirmando que vender mas unidades no siempre deja mas dinero.",
            ),
            (
                "Desempate en el ranking:",
                "En empates de ingreso (Aji de gallina y Pollo broaster con S/ 360; Chairo y Trucha frita con S/ 300), se ubica primero el plato con mayor cantidad de unidades vendidas.",
            ),
            (
                "Promedio y primer plato bajo S/ 250:",
                f"El ingreso total es S/ {self.stats['total_ingreso']} y el promedio por plato es S/ {self.stats['promedio']:.2f} ({self.stats['sobre_promedio']} platos lo superan). El primer plato del ranking con ingreso menor a S/ 250 es Tallarin saltado (S/ 210).",
            ),
            (
                "Trabajo del algoritmo con bandera:",
                "Si la lista ya viene ordenada, la bandera detiene el algoritmo en 1 sola pasada sin intercambios; si viene invertida, realiza el maximo de pasadas, comparaciones e intercambios.",
            ),
        ]

        for titulo, desc in puntos:
            tk.Label(card, text=f"- {titulo}", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card).pack(anchor="w", pady=(6, 2))
            tk.Label(card, text=desc, font=("Segoe UI", 10), fg=self.text_dark, bg=self.bg_card, wraplength=980, justify="left").pack(anchor="w", padx=(14, 4))

        return frame


if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaComedorFemenina(root)
    root.mainloop()
