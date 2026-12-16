import tkinter as tk
from tkinter import messagebox


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_secuencial(arreglo, buscar):
  resultados_texto = ""
  encontrado = 0
  n = len(arreglo)

  # Cabecera y línea divisoria exacta
  resultados_texto += f"{'iteracion':<12} {'i':<6} {'arreglo[i]'}\n"
  resultados_texto += "--------------------------------------------------\n"

  for i in range(n):
    iteracion = i + 1

    if arreglo[i] == buscar:
      resultados_texto += (
          f"{iteracion:<12} {i:<6} {arreglo[i]:<12}    Si\n"
      )
      resultados_texto += "\nElemento encontrado:\n"
      resultados_texto += f"indice: {i}\n"
      resultados_texto += f"iteracion: {iteracion}\n"
      resultados_texto += f"contenido: {arreglo[i]}\n"
      encontrado = 1
      break
    else:
      resultados_texto += (
          f"{iteracion:<12} {i:<6} {arreglo[i]:<12}    No\n"
      )

  if encontrado == 0:
    resultados_texto += (
        f"\nEl numero {buscar} no se encuentra en el arreglo.\n"
    )

  return resultados_texto


# --- FUNCIÓN DE CONTROL DE LA INTERFAZ ---
def ejecutar():
  try:
    texto_arreglo = entrada_arreglo.get()
    if "," in texto_arreglo:
      arreglo = [int(x.strip()) for x in texto_arreglo.split(",") if x.strip()]
    else:
      arreglo = [int(x) for x in texto_arreglo.split() if x.strip()]

    if not arreglo:
      messagebox.showerror("Error", "El arreglo no puede estar vacio.")
      return

    buscar = int(entrada_buscar.get())
  except ValueError:
    messagebox.showerror(
        "Error", "Por favor, ingrese unicamente numeros enteros validos."
    )
    return

  txt_resultado.config(state=tk.NORMAL)
  txt_resultado.delete("1.0", tk.END)

  txt_resultado.insert(tk.END, f"Arreglo ingresado: {arreglo}\n")
  txt_resultado.insert(tk.END, f"Buscar: {buscar}\n\n")

  salida_tabla = buscar_secuencial(arreglo, buscar)
  txt_resultado.insert(tk.END, salida_tabla)

  txt_resultado.config(state=tk.DISABLED)


# --- CONFIGURACIÓN DE LA VENTANA (Estética Pastel Femenina) ---
root = tk.Tk()
root.title("Busqueda Secuencial - Prueba de Escritorio")
root.geometry("580x620")
root.config(bg="#FFF0F5")  # Fondo rosa pastel muy suave

# Título principal
lbl_titulo = tk.Label(
    root,
    text="Busqueda Secuencial",
    font=("Segoe UI", 16, "bold"),
    bg="#FFF0F5",
    fg="#8A2BE2",  # Lila elegante
)
lbl_titulo.pack(pady=12)

# Contenedor de entradas
frame_inputs = tk.Frame(
    root, bg="#FFE4E1", padx=15, pady=15, relief="groove", bd=2
)
frame_inputs.pack(pady=5, padx=20, fill="x")

lbl_arreglo = tk.Label(
    frame_inputs,
    text="Elementos del arreglo (ej: 64, 25, 12, 22, 11):",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
lbl_arreglo.grid(row=0, column=0, sticky="w", pady=3)

entrada_arreglo = tk.Entry(
    frame_inputs, width=32, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
entrada_arreglo.grid(row=1, column=0, pady=5, sticky="w")
entrada_arreglo.insert(0, "64, 25, 12, 22, 11")

lbl_buscar = tk.Label(
    frame_inputs,
    text="Numero que va a buscar:",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
lbl_buscar.grid(row=2, column=0, sticky="w", pady=(8, 3))

entrada_buscar = tk.Entry(
    frame_inputs, width=12, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
entrada_buscar.grid(row=3, column=0, sticky="w", pady=5)
entrada_buscar.insert(0, "22")

# Botón estilizado
btn_ejecutar = tk.Button(
    root,
    text="Ejecutar Busqueda",
    command=ejecutar,
    bg="#D8BFD8",  # Lila pastel
    fg="#4B0082",
    font=("Segoe UI", 11, "bold"),
    activebackground="#FFB6C1",
    relief="raised",
    padx=12,
    pady=6,
)
btn_ejecutar.pack(pady=12)

# Cuadro de resultados
txt_resultado = tk.Text(
    root,
    height=18,
    width=65,
    font=("Consolas", 10),
    bg="#FFFFFF",
    fg="#333333",
    state=tk.DISABLED,
)
txt_resultado.pack(pady=10, padx=20)

root.mainloop()
