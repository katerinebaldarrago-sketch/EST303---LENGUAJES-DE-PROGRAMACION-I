
import tkinter as tk
from tkinter import ttk

# PALETA DE COLORES
MORADO = "#8B5CF6"
MORADO_OSCURO = "#5B3A9E"
AZUL = "#60A5FA"
ROSA = "#F472B6"
FONDO = "#F5F0FF"
BLANCO = "#FFFFFF"
TEXTO = "#49376B"

class TorresHanoi:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Torres de Hanoi")
        self.ventana.geometry("850x620")
        self.ventana.configure(bg=FONDO)
        self.ventana.resizable(False, False)

        self.discos = 3
        self.varillas = [[], [], []]
        self.movimientos = []
        self.paso = 0
        self.ejecutando = False

        self.crear_interfaz()
        self.iniciar_juego()

    def crear_interfaz(self):

        titulo = tk.Label(
            self.ventana,
            text="TORRES DE HANOI",
            font=("Arial", 24, "bold"),
            bg=FONDO,
            fg=MORADO_OSCURO
        )
        titulo.pack(pady=15)

        subtitulo = tk.Label(
            self.ventana,
            text="Resuelve el desafío paso a paso",
            font=("Arial", 11),
            bg=FONDO,
            fg=TEXTO
        )
        subtitulo.pack()

        # PANEL DE CONFIGURACION
        panel = tk.Frame(self.ventana, bg=FONDO)
        panel.pack(pady=15)

        tk.Label(
            panel,
            text="Cantidad de discos:",
            bg=FONDO,
            fg=TEXTO,
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=8)

        self.selector = tk.Spinbox(
            panel,
            from_=1,
            to=6,
            width=5,
            font=("Arial", 12),
            justify="center",
            command=self.iniciar_juego
        )
        self.selector.pack(side="left")

        # AREA DE DIBUJO
        self.canvas = tk.Canvas(
            self.ventana,
            width=790,
            height=330,
            bg=BLANCO,
            highlightthickness=2,
            highlightbackground="#DCCBFF"
        )
        self.canvas.pack(pady=10)

        # INFORMACION
        self.estado = tk.Label(
            self.ventana,
            text="Presiona INICIAR para comenzar",
            font=("Arial", 12, "bold"),
            bg=FONDO,
            fg=MORADO_OSCURO
        )
        self.estado.pack(pady=5)

        self.contador = tk.Label(
            self.ventana,
            text="Movimientos: 0",
            font=("Arial", 11),
            bg=FONDO,
            fg=TEXTO
        )
        self.contador.pack()

        # BOTONES
        botones = tk.Frame(self.ventana, bg=FONDO)
        botones.pack(pady=15)

        tk.Button(
            botones,
            text="▶ INICIAR",
            bg=MORADO,
            fg=BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar
        ).pack(side="left", padx=8)

        tk.Button(
            botones,
            text="↻ REINICIAR",
            bg=AZUL,
            fg=BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar_juego
        ).pack(side="left", padx=8)

        tk.Label(
            self.ventana,
            text="A: Origen       B: Auxiliar       C: Destino",
            bg=FONDO,
            fg=MORADO_OSCURO,
            font=("Arial", 10, "bold")
        ).pack(pady=5)

    # PREPARAR EL JUEGO
    def iniciar_juego(self):

        if self.ejecutando:
            self.ventana.after_cancel(self.temporizador)
            self.ejecutando = False

        self.discos = int(self.selector.get())
        self.varillas = [list(range(self.discos, 0, -1)), [], []]
        self.movimientos = []
        self.paso = 0

        self.dibujar()

        self.estado.config(text="Listo para comenzar")
        self.contador.config(text="Movimientos: 0")

    # ALGORITMO RECURSIVO
    def hanoi(self, n, origen, auxiliar, destino):

        if n == 1:
            self.movimientos.append((origen, destino))

        else:
            self.hanoi(n - 1, origen, destino, auxiliar)

            self.movimientos.append((origen, destino))

            self.hanoi(n - 1, auxiliar, origen, destino)

    # INICIAR LA RESOLUCION
    def iniciar(self):

        if self.ejecutando:
            return

        self.iniciar_juego()

        self.hanoi(
            self.discos,
            0,
            1,
            2
        )

        self.ejecutando = True
        self.estado.config(text="Resolviendo las torres...")
        self.animar()

    # ANIMACION DE MOVIMIENTOS
    def animar(self):

        if self.paso < len(self.movimientos):

            origen, destino = self.movimientos[self.paso]

            disco = self.varillas[origen].pop()
            self.varillas[destino].append(disco)

            self.paso += 1

            self.dibujar()

            self.contador.config(
                text=f"Movimientos: {self.paso} / {len(self.movimientos)}"
            )

            self.estado.config(
                text=f"Disco {disco}: {chr(65+origen)} → {chr(65+destino)}"
            )

            self.temporizador = self.ventana.after(
                650, self.animar
            )

        else:
            self.ejecutando = False
            self.estado.config(
                text="¡Desafío completado!"
            )

    # DIBUJAR LAS TORRES Y LOS DISCOS
    def dibujar(self):

        self.canvas.delete("all")

        posiciones = [150, 395, 640]
        base = 275

        colores = [
            MORADO,
            AZUL,
            ROSA,
            "#A78BFA",
            "#38BDF8",
            "#F9A8D4"
        ]

        # BASE Y VARILLAS
        for i, x in enumerate(posiciones):

            self.canvas.create_line(
                x - 95, base,
                x + 95, base,
                fill=MORADO_OSCURO,
                width=5
            )

            self.canvas.create_line(
                x, 65,
                x, base,
                fill="#C4B5FD",
                width=7
            )

            self.canvas.create_text(
                x, 300,
                text=chr(65 + i),
                fill=MORADO_OSCURO,
                font=("Arial", 15, "bold")
            )

        # DIBUJAR DISCOS
        for i, varilla in enumerate(self.varillas):

            x = posiciones[i]

            for nivel, disco in enumerate(varilla):

                ancho = 35 + disco * 22
                y = base - (nivel + 1) * 24

                color = colores[(disco - 1) % len(colores)]

                self.canvas.create_rectangle(
                    x - ancho // 2,
                    y - 10,
                    x + ancho // 2,
                    y + 10,
                    fill=color,
                    outline=BLANCO,
                    width=2
                )

                self.canvas.create_text(
                    x, y,
                    text=str(disco),
                    fill=BLANCO,
                    font=("Arial", 10, "bold")
                )


# EJECUCION DEL PROGRAMA
if __name__ == "__main__":

    ventana = tk.Tk()
    aplicacion = TorresHanoi(ventana)
    ventana.mainloop()
