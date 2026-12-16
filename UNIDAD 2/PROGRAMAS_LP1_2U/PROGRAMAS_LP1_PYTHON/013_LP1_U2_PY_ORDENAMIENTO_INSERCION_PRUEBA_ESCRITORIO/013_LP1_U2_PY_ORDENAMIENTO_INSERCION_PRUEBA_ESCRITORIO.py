import tkinter as tk

class VisualizadorInsercion:
    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title("Ordenamiento por Insercion")
        self.raiz.geometry("600x560")
        self.raiz.configure(bg="#fcf5f7")
        
        # Datos iniciales basados en tu codigo de C++
        self.arr = [64, 25, 12, 22, 11]
        self.n = len(self.arr)
        
        # Generar los pasos para la prueba de escritorio
        self.pasos = []
        self.generar_pasos()
        self.indice_paso = 0
        
        # Canvas para representar las barras verticales
        self.canvas = tk.Canvas(raiz, width=520, height=200, bg="#ffffff", highlightthickness=1, highlightbackground="#e0c2cb")
        self.canvas.pack(pady=15)
        
        # Area de texto para la prueba de escritorio abajo
        self.texto_log = tk.Text(raiz, height=12, width=70, bg="#ffffff", fg="#4a3b40", font=("Consolas", 9))
        self.texto_log.pack(pady=5)
        
        # Boton para avanzar en el ordenamiento
        self.boton = tk.Button(raiz, text="Siguiente Paso", command=self.siguiente_paso, bg="#d87093", fg="#ffffff", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=5)
        self.boton.pack(pady=10)
        
        # Mostrar el estado inicial
        self.actualizar_vista()

    def generar_pasos(self):
        arr = list(self.arr)
        self.pasos.append({
            "array": list(arr),
            "mensaje": f"Array inicial: {arr}"
        })
        for i in range(1, self.n):
            key = arr[i]
            j = i - 1
            self.pasos.append({
                "array": list(arr),
                "mensaje": f"Pasada {i} (key = {key}):"
            })
            while j >= 0 and arr[j] > key:
                self.pasos.append({
                    "array": list(arr),
                    "mensaje": f"  {arr[j]} > {key} -> Desplaza {arr[j]} a la derecha"
                })
                arr[j + 1] = arr[j]
                j = j - 1
            arr[j + 1] = key
            self.pasos.append({
                "array": list(arr),
                "mensaje": f"  Estado actual: {arr}\n"
            })
        self.pasos.append({
            "array": list(arr),
            "mensaje": f"Array final ordenado: {arr}"
        })

    def actualizar_vista(self):
        if self.indice_paso < len(self.pasos):
            paso = self.pasos[self.indice_paso]
            self.dibujar_barras(paso["array"])
            self.texto_log.insert(tk.END, paso["mensaje"] + "\n")
            self.texto_log.see(tk.END)
            self.indice_paso += 1
        else:
            self.boton.config(state=tk.DISABLED, text="Ordenamiento Finalizado")

    def siguiente_paso(self):
        self.actualizar_vista()

    def dibujar_barras(self, arreglo_actual):
        self.canvas.delete("all")
        max_val = max(self.arr)
        ancho_canvas = 520
        n = len(arreglo_actual)
        ancho_barra = ancho_canvas // n - 15
        
        for idx, val in enumerate(arreglo_actual):
            x0 = idx * (ancho_barra + 15) + 25
            y0 = 180 - (val / max_val) * 130
            x1 = x0 + ancho_barra
            y1 = 180
            
            # Dibujar barra vertical
            self.canvas.create_rectangle(x0, y0, x1, y1, fill="#d87093", outline="#c71585")
            # Mostrar el valor numerico encima de la barra
            self.canvas.create_text(x0 + ancho_barra / 2, y0 - 10, text=str(val), font=("Arial", 10, "bold"), fill="#555555")

if __name__ == "__main__":
    raiz = tk.Tk()
    app = VisualizadorInsercion(raiz)
    raiz.mainloop()
