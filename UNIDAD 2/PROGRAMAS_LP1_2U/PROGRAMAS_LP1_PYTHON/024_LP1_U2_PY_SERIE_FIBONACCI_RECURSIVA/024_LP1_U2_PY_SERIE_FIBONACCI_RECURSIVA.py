import tkinter as tk
from tkinter import messagebox, ttk

# --- Paleta de colores pastel femenina ---
BG_VENTANA = "#FFF0F5"
BG_CONTENEDOR = "#FFE4E1"
BG_PANEL = "#FFF9FB"
COLOR_TEXTO = "#4A154B"
COLOR_SUBTEXTO = "#8B4789"
COLOR_BOTON_G = "#FFB6C1"
COLOR_BOTON_L = "#E6E6FA"
GRADIENTE_BARRAS = [
    "#FFC0CB",
    "#FFB6C1",
    "#FF8093",
    "#FF69B4",
    "#FF1493",
    "#DB7093",
    "#C71585",
    "#BA55D3",
    "#9370DB",
    "#8A2BE2",
]


def fibo(n: int) -> int:
  """Definicion de la pizarra: si n <= 1 retorna n; sino fibo(n-1) + fibo(n-2)."""
  if n <= 1:
    return n
  return fibo(n - 1) + fibo(n - 2)


def construir_prueba_escritorio(n_objetivo: int) -> list[dict]:
  """Genera los pasos desde n = 0 hasta n = n_objetivo (para 10 llega hasta 55)."""
  filas = []
  for n in range(n_objetivo + 1):
    if n <= 1:
      condicion = "n <= 1 (Verdadero)"
      expresion = f"Return {n}"
      f_n1 = "-"
      f_n2 = "-"
      resultado = n
    else:
      val_n1 = fibo(n - 1)
      val_n2 = fibo(n - 2)
      condicion = "n <= 1 (Falso)"
      expresion = f"fibo({n-1}) + fibo({n-2}) = {val_n1} + {val_n2}"
      f_n1 = str(val_n1)
      f_n2 = str(val_n2)
      resultado = val_n1 + val_n2

    filas.append({
        "n": n,
        "condicion": condicion,
        "f_n1": f_n1,
        "f_n2": f_n2,
        "expresion": expresion,
        "resultado": resultado,
    })
  return filas


class AppFibonacciPizarra:

  def __init__(self, root: tk.Tk):
    self.root = root
    self.root.title("Fibonacci - Grafico Animado y Prueba de Escritorio")
    self.root.geometry("1160x660")
    self.root.minsize(1020, 600)
    self.root.configure(bg=BG_VENTANA)

    self.animando = False
    self.after_id = None

    self.configurar_estilos()
    self.crear_interfaz()

  def configurar_estilos(self):
    estilo = ttk.Style()
    estilo.theme_use("clam")

    estilo.configure(
        "Pastel.Treeview",
        background="#FFFFFF",
        foreground=COLOR_TEXTO,
        fieldbackground="#FFFFFF",
        rowheight=28,
        font=("Consolas", 9),
        bordercolor="#FFD1DC",
        lightcolor="#FFE4E1",
        darkcolor="#FFD1DC",
    )
    estilo.configure(
        "Pastel.Treeview.Heading",
        background="#FFD1DC",
        foreground=COLOR_TEXTO,
        font=("Century Gothic", 9, "bold"),
        relief="flat",
    )
    estilo.map(
        "Pastel.Treeview.Heading",
        background=[("active", "#FFB6C1")],
    )
    estilo.map(
        "Pastel.Treeview",
        background=[("selected", "#FCE4EC")],
        foreground=[("selected", COLOR_TEXTO)],
    )

  def crear_interfaz(self):
    # Encabezado superior con la regla de la pizarra
    encabezado = tk.Frame(self.root, bg=BG_VENTANA, padx=20, pady=8)
    encabezado.pack(fill=tk.X)

    tk.Label(
        encabezado,
        text="Sucesion de Fibonacci: fibo(0) = 0, fibo(1) = 1, fibo(n) = fibo(n-1) + fibo(n-2)",
        font=("Century Gothic", 14, "bold"),
        fg=COLOR_TEXTO,
        bg=BG_VENTANA,
    ).pack()

    tk.Label(
        encabezado,
        text="Regla: Si n <= 1 entonces Return n  |  En otro caso: Return fibo(n-1) + fibo(n-2)",
        font=("Consolas", 10),
        fg=COLOR_SUBTEXTO,
        bg=BG_VENTANA,
    ).pack(pady=(2, 0))

    # Barra de controles
    controles = tk.Frame(
        self.root, bg=BG_CONTENEDOR, bd=2, relief="groove", padx=16, pady=8
    )
    controles.pack(fill=tk.X, padx=20, pady=(0, 10))

    tk.Label(
        controles,
        text="Valor de N:",
        font=("Century Gothic", 10, "bold"),
        fg=COLOR_TEXTO,
        bg=BG_CONTENEDOR,
    ).pack(side=tk.LEFT, padx=(0, 6))

    self.entrada_n = tk.Entry(
        controles,
        width=7,
        font=("Segoe UI", 11, "bold"),
        justify="center",
        fg=COLOR_TEXTO,
        bg="#FFFFFF",
    )
    self.entrada_n.insert(0, "10")
    self.entrada_n.pack(side=tk.LEFT, padx=(0, 14))
    self.entrada_n.bind("<Return>", lambda _e: self.iniciar_visualizacion())

    tk.Button(
        controles,
        text="Generar",
        font=("Century Gothic", 10, "bold"),
        bg=COLOR_BOTON_G,
        fg=COLOR_TEXTO,
        activebackground="#FF69B4",
        activeforeground="#FFFFFF",
        cursor="hand2",
        padx=14,
        pady=3,
        bd=1,
        relief="raised",
        command=self.iniciar_visualizacion,
    ).pack(side=tk.LEFT, padx=(0, 8))

    tk.Button(
        controles,
        text="Limpiar",
        font=("Century Gothic", 10, "bold"),
        bg=COLOR_BOTON_L,
        fg=COLOR_TEXTO,
        activebackground="#D8BFD8",
        cursor="hand2",
        padx=12,
        pady=3,
        bd=1,
        relief="raised",
        command=self.limpiar,
    ).pack(side=tk.LEFT, padx=(0, 18))

    tk.Label(
        controles,
        text="Velocidad:",
        font=("Century Gothic", 10, "bold"),
        fg=COLOR_TEXTO,
        bg=BG_CONTENEDOR,
    ).pack(side=tk.LEFT, padx=(0, 6))

    self.escala_vel = tk.Scale(
        controles,
        from_=1,
        to=10,
        orient=tk.HORIZONTAL,
        length=120,
        showvalue=False,
        bg=BG_CONTENEDOR,
        fg=COLOR_TEXTO,
        highlightthickness=0,
        troughcolor="#FFF0F5",
        activebackground="#FF69B4",
    )
    self.escala_vel.set(6)
    self.escala_vel.pack(side=tk.LEFT)

    self.lbl_estado = tk.Label(
        controles,
        text="Listo",
        font=("Century Gothic", 10, "italic"),
        fg=COLOR_SUBTEXTO,
        bg=BG_CONTENEDOR,
    )
    self.lbl_estado.pack(side=tk.RIGHT)

    # Contenedor principal: izquierda barras, derecha prueba de escritorio
    area_principal = tk.Frame(self.root, bg=BG_VENTANA)
    area_principal.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 8))
    area_principal.columnconfigure(0, weight=5)
    area_principal.columnconfigure(1, weight=5)
    area_principal.rowconfigure(0, weight=1)

    # --- Panel Izquierdo: Grafico de Barras ---
    panel_barras = tk.Frame(
        area_principal,
        bg=BG_PANEL,
        bd=2,
        relief="ridge",
        highlightbackground="#FFD1DC",
    )
    panel_barras.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

    tk.Label(
        panel_barras,
        text="Grafico Animado de Barras",
        font=("Century Gothic", 11, "bold"),
        fg=COLOR_TEXTO,
        bg=BG_PANEL,
        pady=6,
    ).pack(fill=tk.X)

    self.canvas = tk.Canvas(
        panel_barras,
        bg="#FFF9FB",
        highlightthickness=0,
    )
    self.canvas.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

    # --- Panel Derecho: Prueba de Escritorio ---
    panel_prueba = tk.Frame(
        area_principal,
        bg=BG_PANEL,
        bd=2,
        relief="ridge",
        highlightbackground="#FFD1DC",
    )
    panel_prueba.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

    tk.Label(
        panel_prueba,
        text="Prueba de Escritorio (Paso a Paso)",
        font=("Century Gothic", 11, "bold"),
        fg=COLOR_TEXTO,
        bg=BG_PANEL,
        pady=6,
    ).pack(fill=tk.X)

    self.lbl_paso_actual = tk.Label(
        panel_prueba,
        text="Esperando ejecucion...",
        font=("Consolas", 9, "bold"),
        fg="#C71585",
        bg="#FCE4EC",
        pady=6,
        wraplength=480,
    )
    self.lbl_paso_actual.pack(fill=tk.X, padx=10, pady=(0, 6))

    frame_tabla = tk.Frame(panel_prueba, bg=BG_PANEL)
    frame_tabla.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

    columnas = ("n", "f_n1", "f_n2", "expresion", "resultado")
    self.tabla = ttk.Treeview(
        frame_tabla,
        columns=columnas,
        show="headings",
        style="Pastel.Treeview",
        selectmode="none",
    )

    config_cols = {
        "n": ("n", 40, tk.CENTER),
        "f_n1": ("fibo(n-1)", 75, tk.CENTER),
        "f_n2": ("fibo(n-2)", 75, tk.CENTER),
        "expresion": ("Evaluacion", 185, tk.CENTER),
        "resultado": ("fibo(n)", 70, tk.CENTER),
    }

    for col, (titulo, ancho, ancla) in config_cols.items():
      self.tabla.heading(col, text=titulo)
      self.tabla.column(col, width=ancho, anchor=ancla, minwidth=38)

    barra_y = ttk.Scrollbar(
        frame_tabla, orient=tk.VERTICAL, command=self.tabla.yview
    )
    self.tabla.configure(yscrollcommand=barra_y.set)

    self.tabla.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    barra_y.pack(side=tk.RIGHT, fill=tk.Y)

    # Secuencia resultante en la parte inferior
    self.lbl_secuencia = tk.Label(
        self.root,
        text="Secuencia: --",
        font=("Consolas", 11, "italic"),
        fg="#8B008B",
        bg=BG_VENTANA,
        wraplength=1100,
        justify="center",
    )
    self.lbl_secuencia.pack(pady=(2, 10))

    self.root.update_idletasks()
    self.dibujar_mensaje_inicial()

  def _retardo_frame(self) -> int:
    return max(2, 18 - self.escala_vel.get())

  def _pausa_paso(self) -> int:
    return max(50, 340 - self.escala_vel.get() * 25)

  def _programar(self, ms: int, callback):
    self.after_id = self.root.after(ms, callback)

  def _cancelar_animacion(self):
    if self.after_id is not None:
      self.root.after_cancel(self.after_id)
      self.after_id = None
    self.animando = False

  def dibujar_mensaje_inicial(self):
    self.canvas.delete("all")
    w = max(self.canvas.winfo_width(), 400)
    h = max(self.canvas.winfo_height(), 300)

    self.canvas.create_line(
        30, h - 36, w - 30, h - 36, fill="#F4A6C1", width=2
    )
    self.canvas.create_text(
        w // 2,
        h // 2,
        text="Ingresa N y presiona Generar para ver\nlas barras y la prueba de escritorio",
        font=("Century Gothic", 11, "italic"),
        fill="#DB7093",
        justify="center",
    )

  def iniciar_visualizacion(self):
    self._cancelar_animacion()

    try:
      n_objetivo = int(self.entrada_n.get().strip())
      if n_objetivo < 0:
        raise ValueError
      if n_objetivo > 18:
        messagebox.showwarning(
            "Limite de visualizacion",
            "Se ajustara a N = 18 para mantener la claridad de las barras.",
        )
        n_objetivo = 18
        self.entrada_n.delete(0, tk.END)
        self.entrada_n.insert(0, "18")
    except ValueError:
      messagebox.showerror(
          "Valor invalido",
          "Ingresa un numero entero mayor o igual a 0.",
      )
      return

    for item in self.tabla.get_children():
      self.tabla.delete(item)

    self.canvas.delete("all")
    self.root.update_idletasks()

    w = max(self.canvas.winfo_width(), 420)
    h = max(self.canvas.winfo_height(), 320)

    filas = construir_prueba_escritorio(n_objetivo)
    total_barras = len(filas)
    self.valores_secuencia = []
    self.lbl_secuencia.config(text="Secuencia: ")
    self.lbl_estado.config(text="Ejecutando...")
    self.animando = True

    margen_izq = 34
    margen_der = 34
    espacio_disp = max(100, w - margen_izq - margen_der)
    ancho_barra = max(12, (espacio_disp // total_barras) - 6)
    espaciado = (
        (espacio_disp - (ancho_barra * total_barras)) // (total_barras + 1)
        if total_barras > 1
        else max(12, (espacio_disp - ancho_barra) // 2)
    )

    max_valor = max((f["resultado"] for f in filas), default=1)
    max_valor = max(max_valor, 1)

    y_suelo = h - 38
    self.canvas.create_line(
        margen_izq - 8, y_suelo, w - margen_der + 8, y_suelo, fill="#F4A6C1", width=2
    )

    self.animar_fila(
        filas=filas,
        indice=0,
        ancho=ancho_barra,
        espaciado=espaciado,
        margen=margen_izq,
        y_suelo=y_suelo,
        h=h,
        max_valor=max_valor,
    )

  def animar_fila(
      self,
      filas: list[dict],
      indice: int,
      ancho: int,
      espaciado: int,
      margen: int,
      y_suelo: int,
      h: int,
      max_valor: int,
  ):
    if not self.animando:
      return

    if indice >= len(filas):
      self.animando = False
      self.lbl_estado.config(text="Completado")
      self.lbl_paso_actual.config(
          text=f"Prueba completada para n = 0 .. {len(filas) - 1}"
      )
      return

    fila = filas[indice]
    valor = fila["resultado"]

    self.lbl_paso_actual.config(
        text=(
            f"n = {fila['n']} | {fila['condicion']} | "
            f"{fila['expresion']} -> fibo({fila['n']}) = {valor}"
        )
    )

    self.tabla.tag_configure("fila_activa", background="#FFE0EC")
    row_id = self.tabla.insert(
        "",
        tk.END,
        values=(
            fila["n"],
            fila["f_n1"],
            fila["f_n2"],
            fila["expresion"],
            valor,
        ),
        tags=("fila_activa",),
    )
    self.tabla.see(row_id)

    hijos = self.tabla.get_children()
    if len(hijos) > 1:
      self.tabla.item(hijos[-2], tags=())

    self.valores_secuencia.append(str(valor))
    self.lbl_secuencia.config(
        text="Secuencia: " + ", ".join(self.valores_secuencia)
    )

    altura_util = max(70, h - 105)
    altura_final = int((valor / max_valor) * altura_util) + (
        6 if valor == 0 else 10
    )

    x1 = margen + indice * (ancho + espaciado)
    x2 = x1 + ancho
    y_final = y_suelo - altura_final

    color = GRADIENTE_BARRAS[indice % len(GRADIENTE_BARRAS)]
    barra_id = self.canvas.create_rectangle(
        x1, y_suelo, x2, y_suelo, fill=color, outline="#FFFFFF", width=1.5
    )

    self.canvas.create_text(
        (x1 + x2) // 2,
        y_suelo + 15,
        text=f"n={indice}",
        font=("Century Gothic", 8, "bold"),
        fill=COLOR_SUBTEXTO,
    )

    self.crecer_barra(
        barra_id=barra_id,
        x1=x1,
        x2=x2,
        y_suelo=y_suelo,
        y_actual=y_suelo,
        y_final=y_final,
        valor=valor,
        filas=filas,
        indice=indice,
        ancho=ancho,
        espaciado=espaciado,
        margen=margen,
        h=h,
        max_valor=max_valor,
    )

  def crecer_barra(
      self,
      barra_id: int,
      x1: int,
      x2: int,
      y_suelo: int,
      y_actual: int,
      y_final: int,
      valor: int,
      filas: list[dict],
      indice: int,
      ancho: int,
      espaciado: int,
      margen: int,
      h: int,
      max_valor: int,
  ):
    if not self.animando:
      return

    paso = max(3, int(6 + self.escala_vel.get() * 1.2))
    if y_actual > y_final:
      siguiente_y = max(y_final, y_actual - paso)
      self.canvas.coords(barra_id, x1, siguiente_y, x2, y_suelo)
      self._programar(
          self._retardo_frame(),
          lambda: self.crecer_barra(
              barra_id,
              x1,
              x2,
              y_suelo,
              siguiente_y,
              y_final,
              valor,
              filas,
              indice,
              ancho,
              espaciado,
              margen,
              h,
              max_valor,
          ),
      )
    else:
      cx = (x1 + x2) // 2
      self.canvas.create_text(
          cx,
          y_final - 12,
          text=str(valor),
          font=("Century Gothic", 9, "bold"),
          fill=COLOR_TEXTO,
      )

      self._programar(
          self._pausa_paso(),
          lambda: self.animar_fila(
              filas,
              indice + 1,
              ancho,
              espaciado,
              margen,
              y_suelo,
              h,
              max_valor,
          ),
      )

  def limpiar(self):
    self._cancelar_animacion()
    self.entrada_n.delete(0, tk.END)
    self.entrada_n.insert(0, "10")
    for item in self.tabla.get_children():
      self.tabla.delete(item)
    self.lbl_paso_actual.config(text="Esperando ejecucion...")
    self.lbl_secuencia.config(text="Secuencia: --")
    self.lbl_estado.config(text="Listo")
    self.dibujar_mensaje_inicial()


if __name__ == "__main__":
  root = tk.Tk()
  app = AppFibonacciPizarra(root)
  root.mainloop()