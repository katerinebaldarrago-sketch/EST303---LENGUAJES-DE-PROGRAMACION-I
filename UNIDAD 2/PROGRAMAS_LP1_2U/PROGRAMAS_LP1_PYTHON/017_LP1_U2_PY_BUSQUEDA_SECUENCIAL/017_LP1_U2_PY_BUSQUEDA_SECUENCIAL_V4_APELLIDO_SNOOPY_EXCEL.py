import random
import tkinter as tk
from tkinter import filedialog, messagebox
from fpdf import FPDF
import openpyxl

# Lista global para almacenar los registros activos (hasta 10)
registros = []
ultimo_resultado_texto = ""
ultimo_apellido_buscado = ""


# --- DIBUJO Y ANIMACIÓN DE SNOOPY EN CANVAS NATIVO ---
class SnoopyAnimado(tk.Canvas):

  def __init__(self, master, **kwargs):
    super().__init__(
        master, width=120, height=110, highlightthickness=0, **kwargs
    )
    self.oreja_arriba = False
    self.dibujar_snoopy()
    self.animar()

  def dibujar_snoopy(self):
    self.delete("all")
    # Sombra suave pastel
    self.create_oval(25, 92, 95, 104, fill="#F8C8DC", outline="")

    # Cuerpo / Cuello y collar rojo
    self.create_oval(45, 72, 75, 96, fill="#FFFFFF", outline="#222222", width=2)
    self.create_rectangle(
        47, 73, 73, 79, fill="#E63946", outline="#222222", width=1.5
    )

    # Cabeza (hocico y cráneo)
    self.create_oval(24, 34, 72, 68, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(46, 20, 88, 66, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(32, 36, 78, 65, fill="#FFFFFF", outline="")

    # Nariz negra brillante
    self.create_oval(20, 42, 31, 51, fill="#222222", outline="#222222")
    self.create_oval(22, 44, 25, 46, fill="#FFFFFF", outline="")

    # Sonrisa tierna
    self.create_arc(
        30, 45, 58, 62, start=200, extent=130, style=tk.ARC, width=2
    )

    # Ojito
    self.create_oval(52, 35, 56, 42, fill="#222222", outline="")

    # Oreja animada
    if self.oreja_arriba:
      self.create_oval(
          68, 32, 96, 62, fill="#222222", outline="#222222", width=2
      )
      self.create_text(
          98, 22, text="<3", fill="#FF69B4", font=("Segoe UI", 10, "bold")
      )
    else:
      self.create_oval(
          66, 38, 86, 76, fill="#222222", outline="#222222", width=2
      )

  def animar(self):
    self.oreja_arriba = not self.oreja_arriba
    self.dibujar_snoopy()
    self.after(650, self.animar)


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_por_apellido_paterno(lista_registros, apellido_buscar):
  resultados_texto = ""
  encontrado = 0
  n = len(lista_registros)

  resultados_texto += f"{'iteracion':<12} {'i':<6} {'Apellido Paterno':<18}\n"
  resultados_texto += (
      "------------------------------------------------------------\n"
  )

  for i in range(n):
    iteracion = i + 1
    reg = lista_registros[i]
    paterno_actual = reg["paterno"]

    coincide = paterno_actual.strip().lower() == apellido_buscar.strip().lower()

    if coincide:
      resultados_texto += (
          f"{iteracion:<12} {i:<6} {paterno_actual:<18}    Si\n"
      )
      resultados_texto += "\nElemento encontrado:\n"
      resultados_texto += f"indice: {i}\n"
      resultados_texto += f"iteracion: {iteracion}\n"
      resultados_texto += (
          f"contenido: DNI: {reg['dni']} | Apellidos y Nombres: {reg['paterno']}"
          f" {reg['materno']}, {reg['nombre']}\n"
      )
      encontrado = 1
      break
    else:
      resultados_texto += (
          f"{iteracion:<12} {i:<6} {paterno_actual:<18}    No\n"
      )

  if encontrado == 0:
    resultados_texto += (
        f"\nEl apellido paterno '{apellido_buscar}' no se encuentra en los"
        " registros.\n"
    )

  return resultados_texto


# --- CARGAR EXCEL Y EXTRAER 10 ALEATORIOS ---
def cargar_desde_excel():
  animar_boton(btn_excel, "#E6E6FA", "#FFB6C1")
  ruta_archivo = filedialog.askopenfilename(
      title="Seleccionar archivo Excel",
      filetypes=[("Archivos Excel", "*.xlsx")],
  )
  if not ruta_archivo:
    return

  try:
    wb = openpyxl.load_workbook(ruta_archivo, data_only=True)
    hoja = wb.active
    todos_los_datos = []

    for idx, fila in enumerate(hoja.iter_rows(values_only=True)):
      if not fila or len(fila) < 4:
        continue
      if idx == 0 and str(fila[0]).strip().lower() in ["dni", "codigo", "id"]:
        continue

      dni = str(fila[0]).strip() if fila[0] is not None else ""
      paterno = str(fila[1]).strip() if fila[1] is not None else ""
      materno = str(fila[2]).strip() if fila[2] is not None else ""
      nombre = str(fila[3]).strip() if fila[3] is not None else ""

      if dni and paterno and nombre:
        todos_los_datos.append((dni, paterno, materno, nombre))

    if not todos_los_datos:
      messagebox.showerror(
          "Error",
          "No se encontraron filas validas (Columnas: DNI, Paterno, Materno,"
          " Nombre).",
      )
      return

    cantidad_muestra = min(10, len(todos_los_datos))
    seleccionados = random.sample(todos_los_datos, cantidad_muestra)

    for i in range(10):
      entradas_dni[i].delete(0, tk.END)
      entradas_paterno[i].delete(0, tk.END)
      entradas_materno[i].delete(0, tk.END)
      entradas_nombre[i].delete(0, tk.END)

      if i < len(seleccionados):
        entradas_dni[i].insert(0, seleccionados[i][0])
        entradas_paterno[i].insert(0, seleccionados[i][1])
        entradas_materno[i].insert(0, seleccionados[i][2])
        entradas_nombre[i].insert(0, seleccionados[i][3])

    guardar_registros(silencioso=True)
    messagebox.showinfo(
        "Excel Cargado",
        f"Se leyeron {len(todos_los_datos)} registros y se seleccionaron"
        f" {cantidad_muestra} aleatorios.",
    )
  except Exception as e:
    messagebox.showerror("Error al leer Excel", f"Detalle: {e}")


# --- EXPORTAR RESULTADO DE BÚSQUEDA A PDF ---
def descargar_pdf():
  animar_boton(btn_pdf, "#FFD1DC", "#D8BFD8")
  if not ultimo_resultado_texto:
    messagebox.showwarning(
        "Sin datos", "Primero realice una busqueda para poder descargar el PDF."
    )
    return

  ruta_guardado = filedialog.asksaveasfilename(
      defaultextension=".pdf",
      filetypes=[("Archivo PDF", "*.pdf")],
      initialfile=f"Busqueda_{ultimo_apellido_buscado}.pdf",
      title="Guardar reporte en PDF",
  )
  if not ruta_guardado:
    return

  try:
    pdf = FPDF()
    pdf.add_page()

    pdf.set_fill_color(255, 228, 225)
    pdf.set_text_color(138, 43, 226)
    pdf.set_font("Arial", "B", 15)
    pdf.cell(
        0,
        12,
        "Reporte de Busqueda Secuencial",
        ln=True,
        align="C",
        fill=True,
    )
    pdf.ln(6)

    pdf.set_text_color(40, 40, 40)
    pdf.set_font("Courier", size=10)

    for linea in ultimo_resultado_texto.split("\n"):
      linea_segura = linea.encode("latin-1", "replace").decode("latin-1")
      pdf.cell(0, 6, linea_segura, ln=True)

    pdf.output(ruta_guardado)
    messagebox.showinfo(
        "PDF Guardado", "El reporte PDF se descargo correctamente."
    )
  except Exception as e:
    messagebox.showerror("Error", f"No se pudo generar el PDF: {e}")


# --- ANIMACIONES DE INTERFAZ ---
def animar_boton(btn, color_original, color_animacion):
  btn.config(bg=color_animacion)
  root.after(120, lambda: btn.config(bg="#FFFFFF"))
  root.after(240, lambda: btn.config(bg=color_original))


def mostrar_texto_animado(texto_completo, index=0):
  if index == 0:
    txt_resultado.config(state=tk.NORMAL)
    txt_resultado.delete("1.0", tk.END)

  if index < len(texto_completo):
    txt_resultado.insert(tk.END, texto_completo[index])
    txt_resultado.see(tk.END)
    root.after(4, lambda: mostrar_texto_animado(texto_completo, index + 1))
  else:
    txt_resultado.config(state=tk.DISABLED)


# --- GUARDAR Y BUSCAR ---
def guardar_registros(silencioso=False):
  global registros
  registros = []
  if not silencioso:
    animar_boton(btn_guardar, "#D8BFD8", "#FFB6C1")

  for i in range(10):
    dni = entradas_dni[i].get().strip()
    paterno = entradas_paterno[i].get().strip()
    materno = entradas_materno[i].get().strip()
    nombre = entradas_nombre[i].get().strip()

    if dni and paterno and nombre:
      registros.append({
          "dni": dni,
          "paterno": paterno,
          "materno": materno,
          "nombre": nombre,
      })

  if not registros:
    if not silencioso:
      messagebox.showerror("Error", "Debe ingresar al menos un registro valido.")
    return

  if not silencioso:
    messagebox.showinfo(
        "Exito", f"Se guardaron {len(registros)} registros activos."
    )


def ejecutar_busqueda():
  global ultimo_resultado_texto, ultimo_apellido_buscado
  animar_boton(btn_ejecutar, "#D8BFD8", "#FFB6C1")

  if not registros:
    guardar_registros(silencioso=True)
    if not registros:
      messagebox.showwarning(
          "Advertencia", "Cargue un Excel o ingrese datos primero."
      )
      return

  apellido_buscar = entrada_buscar.get().strip()
  if not apellido_buscar:
    messagebox.showerror("Error", "Ingrese un apellido paterno para buscar.")
    return

  texto_inicial = (
      f"Registros activos en memoria: {len(registros)} elementos\n"
      f"Buscar Apellido Paterno: {apellido_buscar}\n\n"
  )
  salida_tabla = buscar_por_apellido_paterno(registros, apellido_buscar)

  ultimo_apellido_buscado = apellido_buscar
  ultimo_resultado_texto = texto_inicial + salida_tabla

  mostrar_texto_animado(ultimo_resultado_texto)


# --- CONFIGURACIÓN DE LA VENTANA PRINCIPAL ---
root = tk.Tk()
root.title("Busqueda Secuencial - Snoopy & Excel")
root.geometry("780x880")
root.config(bg="#FFF0F5")

frame_header = tk.Frame(root, bg="#FFE4E1", bd=2, relief="groove")
frame_header.pack(pady=10, fill="x", padx=15)

snoopy = SnoopyAnimado(frame_header, bg="#FFE4E1")
snoopy.pack(side=tk.LEFT, padx=15)

frame_titulos = tk.Frame(frame_header, bg="#FFE4E1")
frame_titulos.pack(side=tk.LEFT, expand=True, fill="both", pady=10)

lbl_titulo = tk.Label(
    frame_titulos,
    text="Busqueda Secuencial Interactiva",
    font=("Segoe UI", 16, "bold"),
    bg="#FFE4E1",
    fg="#8A2BE2",
)
lbl_titulo.pack(anchor="w")

lbl_subtitulo = tk.Label(
    frame_titulos,
    text="Importacion aleatoria desde Excel (10 registros) y reporte PDF",
    font=("Segoe UI", 9, "italic"),
    bg="#FFE4E1",
    fg="#6A5ACD",
)
lbl_subtitulo.pack(anchor="w", pady=2)

btn_excel = tk.Button(
    frame_titulos,
    text="Adjuntar Excel (.xlsx) - 10 Aleatorios",
    command=cargar_desde_excel,
    bg="#E6E6FA",
    fg="#4B0082",
    font=("Segoe UI", 9, "bold"),
    padx=10,
    pady=4,
    relief="raised",
)
btn_excel.pack(anchor="w", pady=6)

frame_form = tk.LabelFrame(
    root,
    text=" Muestra Activa (10 Registros) ",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10, "bold"),
    padx=12,
    pady=8,
)
frame_form.pack(pady=4, padx=15, fill="x")

tk.Label(
    frame_form, text="DNI", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=1, padx=5)
tk.Label(
    frame_form, text="A. Paterno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=2, padx=5)
tk.Label(
    frame_form, text="A. Materno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=3, padx=5)
tk.Label(
    frame_form,
    text="Nombres",
    bg="#FFE4E1",
    font=("Segoe UI", 9, "bold"),
).grid(row=0, column=4, padx=5)

entradas_dni = []
entradas_paterno = []
entradas_materno = []
entradas_nombre = []

ejemplos_iniciales = [
    ("45123456", "Churata", "Yucra", "Licia D' Aline"),
    ("78451236", "Mamani", "Roque", "Reynaldo"),
    ("12345678", "Condori", "Vilca", "Jorge Luis"),
    ("98765432", "Perez", "Gomez", "Ana Maria"),
    ("45678912", "Quispe", "Flores", "Carlos Alberto"),
]

for i in range(10):
  tk.Label(
      frame_form, text=f"[{i}]", bg="#FFE4E1", font=("Segoe UI", 8, "bold")
  ).grid(row=i + 1, column=0, sticky="w", pady=2)

  e_dni = tk.Entry(frame_form, width=11, font=("Segoe UI", 9))
  e_dni.grid(row=i + 1, column=1, padx=5, pady=2)
  entradas_dni.append(e_dni)

  e_pat = tk.Entry(frame_form, width=14, font=("Segoe UI", 9))
  e_pat.grid(row=i + 1, column=2, padx=5, pady=2)
  entradas_paterno.append(e_pat)

  e_mat = tk.Entry(frame_form, width=14, font=("Segoe UI", 9))
  e_mat