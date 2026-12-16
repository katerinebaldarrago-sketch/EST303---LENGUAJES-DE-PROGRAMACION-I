import math
import os
import random
import struct
import tempfile
import tkinter as tk
import wave

try:
    import winsound

    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False


class TorresHanoiPastel3D:
    def __init__(self, root):
        self.root = root
        self.root.title("Torres de Hanoi 3D - Antartida, Pinguino Bonis y Nueva Musica")
        self.root.geometry("1200x740")
        self.root.minsize(1020, 650)
        self.root.configure(bg="#F2FAFF")

        # Paleta pastel antartica (hielo, rosa polar, lila aurora, menta glacial)
        self.bg_main = "#F2FAFF"
        self.bg_panel = "#DCEEFB"
        self.bg_canvas = "#F7FCFF"
        self.bg_side = "#EEF7FE"
        self.accent_rose = "#F06292"
        self.accent_lilac = "#9575CD"
        self.accent_mint = "#26A69A"
        self.accent_peach = "#FF9E80"
        self.accent_sky = "#5C9CE6"
        self.text_ink = "#243B53"
        self.rod_pastel = "#7EC8E3"
        self.base_pastel = "#B8E1FF"

        # Paleta de discos cilindricos 3D: (cuerpo cilindrico, sombra 3D, tapa superior iluminada)
        self.disk_3d_palette = [
            ("#FF9EBB", "#CC5E80", "#FFE0EA"),
            ("#B3E5FC", "#6BA8C7", "#E6F7FF"),
            ("#FFD180", "#C98D34", "#FFF0CC"),
            ("#A5F3E3", "#58A899", "#E0FCF6"),
            ("#E1BEE7", "#9C6EA6", "#F8ECFA"),
            ("#C5CAE9", "#7E85B5", "#EAEDFF"),
            ("#FFCCBC", "#C48774", "#FFE9E0"),
            ("#F48FB1", "#B35275", "#FFD6E5"),
            ("#80DEEA", "#4397A3", "#D4F8FC"),
            ("#Dcedc8", "#8EA872", "#F3FAEB"),
        ]

        self.confetti_colors = [
            "#FF80AB",
            "#80DEEA",
            "#CE93D8",
            "#FFD180",
            "#A5F3E3",
            "#90CAF9",
            "#F48FB1",
        ]

        self.num_disks = 3
        self.towers = {"A": [], "B": [], "C": []}
        self.disk_items = {}
        self.disk_to_tower = {}
        self.moves_queue = []
        self.trace_steps = []
        self.manual_history = []
        self.trace_cards = []
        self.active_trace_idx = 0
        self.move_count = 0
        self.is_animating = False
        self.auto_mode = False
        self.victory_shown = False
        self.sound_enabled = True
        self.music_enabled = True
        self.music_wav_path = None
        self.job_id = None
        self.ambient_id = None

        self.char_x = 180.0
        self.char_y = 480.0
        self.hop_phase = 0.0
        self.current_hop = 0.0
        self.tail_phase = 0.0
        self.aurora_phase = 0.0
        self.blink_timer = 0
        self.is_blinking = False
        self.celebrate_hop = 0.0
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.hover_tower = None
        self.confetti_particles = []

        self.clouds = [
            {"x": 120.0, "y": 48.0, "speed": 0.42, "scale": 1.0},
            {"x": 420.0, "y": 38.0, "speed": 0.30, "scale": 0.85},
            {"x": 690.0, "y": 56.0, "speed": 0.48, "scale": 1.1},
        ]
        self.snowflakes = [
            {
                "x": random.uniform(20.0, 760.0),
                "y": random.uniform(10.0, 420.0),
                "r": random.uniform(2.0, 4.3),
                "vy": random.uniform(0.9, 2.2),
                "sway": random.uniform(0.0, math.pi * 2.0),
                "speed_sway": random.uniform(0.04, 0.09),
            }
            for _ in range(36)
        ]

        self._build_ui()
        self._bind_mouse_events()
        self._init_background_music()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(50, self.prepare_session)
        self._start_ambient_loop()

    def _build_new_music_wav(self, filepath):
        """Genera una nueva melodia cristalina antartica en bucle."""
        sample_rate = 22050
        note_dur = 0.21
        samples_per_note = int(sample_rate * note_dur)

        # Nueva melodia alegre estilo carillon polar (Do mayor / La menor / Fa mayor / Sol mayor)
        melody = [
            523.25, 659.25, 783.99, 1046.50, 880.00, 783.99,
            659.25, 880.00, 783.99, 659.25, 587.33, 659.25,
            698.46, 880.00, 1046.50, 987.77, 880.00, 698.46,
            783.99, 987.77, 1174.66, 1046.50, 783.99, 659.25,
        ]

        frames = bytearray()
        for freq in melody:
            for i in range(samples_per_note):
                t = i / sample_rate
                env = math.sin(math.pi * (i / samples_per_note)) ** 0.85
                val = (
                    0.55 * math.sin(2.0 * math.pi * freq * t)
                    + 0.30 * math.sin(2.0 * math.pi * (freq * 2.0) * t)
                    + 0.15 * math.sin(2.0 * math.pi * (freq * 0.5) * t)
                )
                sample = int(max(-1.0, min(1.0, val * env * 0.12)) * 32767)
                frames.extend(struct.pack("<h", sample))

        with wave.open(filepath, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(bytes(frames))

    def _init_background_music(self):
        if not HAS_WINSOUND:
            return
        try:
            fd, path = tempfile.mkstemp(suffix=".wav", prefix="hanoi_antartida_music_")
            os.close(fd)
            self._build_new_music_wav(path)
            self.music_wav_path = path
            if self.music_enabled:
                self._play_background_music()
        except OSError:
            self.music_wav_path = None

    def _play_background_music(self):
        if not HAS_WINSOUND or not self.music_wav_path or not os.path.exists(self.music_wav_path):
            return
        try:
            winsound.PlaySound(
                self.music_wav_path,
                winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC,
            )
        except RuntimeError:
            pass

    def _stop_background_music(self):
        if not HAS_WINSOUND:
            return
        try:
            winsound.PlaySound(None, winsound.SND_PURGE)
        except RuntimeError:
            pass

    def toggle_music(self):
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            self.music_btn.config(text="Musica: ON", bg="#7E57C2")
            self._play_background_music()
        else:
            self.music_btn.config(text="Musica: OFF", bg="#90A4AE")
            self._stop_background_music()

    def _on_close(self):
        self._stop_background_music()
        if self.music_wav_path and os.path.exists(self.music_wav_path):
            try:
                os.remove(self.music_wav_path)
            except OSError:
                pass
        self.root.destroy()

    def _play_tone(self, freq, duration_ms):
        if not self.sound_enabled or not HAS_WINSOUND:
            return
        if self.auto_mode and self.num_disks >= 8:
            return
        try:
            winsound.Beep(int(freq), int(duration_ms))
        except RuntimeError:
            pass

    def _play_victory_fanfare(self):
        if not self.sound_enabled or not HAS_WINSOUND:
            return
        notes = [(523, 105), (659, 105), (784, 105), (1046, 210)]
        for idx, (freq, dur) in enumerate(notes):
            self.root.after(idx * 120, lambda f=freq, d=dur: self._play_tone(f, d))

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        if self.sound_enabled:
            self.sound_btn.config(text="Sonido: ON", bg="#26A69A")
            self._play_tone(660, 80)
        else:
            self.sound_btn.config(text="Sonido: OFF", bg="#90A4AE")

    def _build_ui(self):
        header = tk.Frame(self.root, bg=self.bg_panel, pady=10, padx=20)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Torres de Hanoi 3D - Antartida & Pinguino (1 a 20 Discos)",
            font=("TkDefaultFont", 14, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
        ).pack(side="left")

        right_hdr = tk.Frame(header, bg=self.bg_panel)
        right_hdr.pack(side="right")

        self.counter_lbl = tk.Label(
            right_hdr,
            text="Paso: 0 / 7",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#5E35B1",
        )
        self.counter_lbl.pack(side="left", padx=(0, 10))

        self.music_btn = tk.Button(
            right_hdr,
            text="Musica: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#7E57C2",
            fg="white",
            activebackground="#5E35B1",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_music,
        )
        self.music_btn.pack(side="left", padx=(0, 6))

        self.sound_btn = tk.Button(
            right_hdr,
            text="Sonido: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#26A69A",
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_sound,
        )
        self.sound_btn.pack(side="left", padx=(0, 6))

        tk.Button(
            right_hdr,
            text="Manual de Usuario",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_sky,
            fg="white",
            activebackground="#4285D4",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.open_user_manual,
        ).pack(side="left")

        controls = tk.Frame(self.root, bg=self.bg_main, pady=8, padx=20)
        controls.pack(fill="x")

        tk.Label(
            controls,
            text="Discos (1-20):",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.disk_var = tk.IntVar(value=3)
        self.disk_spin = tk.Spinbox(
            controls,
            from_=1,
            to=20,
            width=4,
            textvariable=self.disk_var,
            font=("TkDefaultFont", 10),
            bg="#FFFFFF",
            fg=self.text_ink,
            command=self.on_disk_change,
        )
        self.disk_spin.pack(side="left", padx=(0, 12))

        tk.Label(
            controls,
            text="Velocidad:",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.speed_var = tk.IntVar(value=450)
        self.speed_scale = tk.Scale(
            controls,
            from_=50,
            to=1100,
            resolution=50,
            orient="horizontal",
            variable=self.speed_var,
            bg=self.bg_main,
            fg=self.text_ink,
            highlightthickness=0,
            troughcolor="#B8E1FF",
            length=115,
        )
        self.speed_scale.pack(side="left", padx=(0, 12))

        self.auto_btn = tk.Button(
            controls,
            text="Auto",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_rose,
            fg="white",
            activebackground=self.accent_lilac,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.toggle_auto,
        )
        self.auto_btn.pack(side="left", padx=3)

        self.step_btn = tk.Button(
            controls,
            text="Siguiente Paso",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_mint,
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.run_single_step,
        )
        self.step_btn.pack(side="left", padx=3)

        self.reset_btn = tk.Button(
            controls,
            text="Reiniciar",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_lilac,
            fg="white",
            activebackground=self.accent_rose,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.prepare_session,
        )
        self.reset_btn.pack(side="left", padx=3)

        main_body = tk.Frame(self.root, bg=self.bg_main, padx=20)
        main_body.pack(fill="both", expand=True, pady=(0, 8))

        left_pane = tk.Frame(main_body, bg=self.bg_main)
        left_pane.pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.canvas = tk.Canvas(
            left_pane,
            bg=self.bg_canvas,
            highlightbackground="#90CAF9",
            highlightthickness=2,
            cursor="hand2",
        )
        self.canvas.pack(fill="both", expand=True)

        move_bar = tk.Frame(
            left_pane,
            bg=self.bg_side,
            pady=6,
            padx=10,
            highlightbackground="#90CAF9",
            highlightthickness=1,
        )
        move_bar.pack(fill="x", pady=(6, 0))

        tk.Label(
            move_bar,
            text="Desplazar Pinguino:",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.bg_side,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 6))

        btn_style = {
            "font": ("TkDefaultFont", 9, "bold"),
            "fg": "white",
            "relief": "flat",
            "padx": 8,
            "pady": 3,
        }

        tk.Button(
            move_bar, text="Izquierda", bg=self.accent_lilac,
            command=lambda: self.nudge_character(-28), **btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar, text="Derecha", bg=self.accent_lilac,
            command=lambda: self.nudge_character(28), **btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar, text="Subir", bg=self.accent_peach,
            command=lambda: self.adjust_lift(16), **btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar, text="Bajar", bg=self.accent_peach,
            command=lambda: self.adjust_lift(-16), **btn_style
        ).pack(side="left", padx=(2, 10))

        tk.Button(
            move_bar, text="Ir Torre A", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("A"), **btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar, text="Ir Torre B", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("B"), **btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar, text="Ir Torre C", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("C"), **btn_style
        ).pack(side="left", padx=2)

        manual_bar = tk.Frame(
            left_pane,
            bg="#E3F2FD",
            pady=6,
            padx=10,
            highlightbackground="#80DEEA",
            highlightthickness=1,
        )
        manual_bar.pack(fill="x", pady=(4, 0))

        tk.Label(
            manual_bar,
            text="Modo Manual:",
            font=("TkDefaultFont", 9, "bold"),
            bg="#E3F2FD",
            fg="#1565C0",
        ).pack(side="left", padx=(0, 6))

        self.tower_var = tk.StringVar(value="A")
        for t_name in ("A", "B", "C"):
            tk.Radiobutton(
                manual_bar,
                text=f"Torre {t_name}",
                variable=self.tower_var,
                value=t_name,
                font=("TkDefaultFont", 9, "bold"),
                bg="#E3F2FD",
                fg=self.text_ink,
                selectcolor="#B3E5FC",
                command=lambda name=t_name: self.select_and_go_tower(name),
            ).pack(side="left", padx=3)

        self.pick_btn = tk.Button(
            manual_bar,
            text="Tomar Disco",
            bg="#7E57C2",
            command=self.manual_pick_disk,
            **btn_style,
        )
        self.pick_btn.pack(side="left", padx=(8, 3))

        self.drop_btn = tk.Button(
            manual_bar,
            text="Soltar en Torre",
            bg="#26A69A",
            command=self.manual_drop_disk,
            **btn_style,
        )
        self.drop_btn.pack(side="left", padx=3)

        side_pane = tk.Frame(
            main_body,
            width=360,
            bg=self.bg_side,
            highlightbackground="#90CAF9",
            highlightthickness=2,
        )
        side_pane.pack(side="right", fill="y")
        side_pane.pack_propagate(False)

        tk.Label(
            side_pane,
            text="Prueba de Escritorio (Traza)",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
            pady=8,
        ).pack(fill="x")

        self.trace_canvas = tk.Canvas(
            side_pane,
            bg="#FFFFFF",
            highlightthickness=0,
        )
        self.trace_scrollbar = tk.Scrollbar(
            side_pane,
            orient="vertical",
            command=self.trace_canvas.yview,
        )
        self.trace_inner = tk.Frame(self.trace_canvas, bg="#FFFFFF", padx=8, pady=8)

        self.trace_inner.bind(
            "<Configure>",
            lambda e: self.trace_canvas.configure(scrollregion=self.trace_canvas.bbox("all")),
        )
        self.trace_canvas.create_window((0, 0), window=self.trace_inner, anchor="nw")
        self.trace_canvas.configure(yscrollcommand=self.trace_scrollbar.set)

        self.trace_scrollbar.pack(side="right", fill="y")
        self.trace_canvas.pack(side="left", fill="both", expand=True)

        footer = tk.Frame(self.root, bg=self.bg_panel, pady=8, padx=20)
        footer.pack(fill="x")

        self.status_lbl = tk.Label(
            footer,
            text="Listo en la Antartida. Arrastra un disco 3D superior o guia al pinguino 3D.",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_panel,
            fg=self.text_ink,
        )
        self.status_lbl.pack(anchor="w")

    def _spawn_confetti(self):
        w_can = max(self.canvas.winfo_width(), 760)
        self.confetti_particles = []
        for _ in range(105):
            self.confetti_particles.append(
                {
                    "x": random.uniform(20.0, w_can - 20.0),
                    "y": random.uniform(-220.0, 20.0),
                    "vx": random.uniform(-1.8, 1.8),
                    "vy": random.uniform(2.4, 5.5),
                    "size": random.uniform(6.0, 11.5),
                    "angle": random.uniform(0.0, math.pi * 2.0),
                    "v_angle": random.uniform(-0.24, 0.24),
                    "color": random.choice(self.confetti_colors),
                }
            )

    def _update_confetti(self):
        if not self.confetti_particles:
            return
        w_can = max(self.canvas.winfo_width(), 760)
        h_can = max(self.canvas.winfo_height(), 450)
        for p in self.confetti_particles:
            p["x"] += p["vx"] + math.sin(p["angle"]) * 0.8
            p["y"] += p["vy"]
            p["angle"] += p["v_angle"]
            if p["y"] > h_can + 20:
                p["x"] = random.uniform(20.0, w_can - 20.0)
                p["y"] = random.uniform(-50.0, -10.0)

    def _draw_confetti(self):
        self.canvas.delete("confetti")
        for p in self.confetti_particles:
            cx, cy = p["x"], p["y"]
            r = p["size"] * 0.5
            w_factor = max(0.25, abs(math.cos(p["angle"])))
            rx = r * w_factor
            ry = r * 0.65
            self.canvas.create_rectangle(
                cx - rx, cy - ry, cx + rx, cy + ry,
                fill=p["color"], outline="", tags="confetti"
            )

    def _draw_victory_banner(self):
        self.canvas.delete("victory_banner")
        if not self.victory_shown:
            return

        w_can = max(self.canvas.winfo_width(), 760)
        h_can = max(self.canvas.winfo_height(), 450)
        box_w = min(450.0, w_can * 0.62)
        box_h = 152.0
        x1 = (w_can - box_w) / 2.0
        y1 = max(26.0, h_can * 0.16)
        x2 = x1 + box_w
        y2 = y1 + box_h

        self.canvas.create_rectangle(
            x1 + 5, y1 + 5, x2 + 5, y2 + 5,
            fill="#B3E5FC", outline="", tags="victory_banner"
        )
        self.canvas.create_rectangle(
            x1, y1, x2, y2,
            fill="#F7FCFF", outline="#0288D1", width=2.5, tags="victory_banner"
        )
        self.canvas.create_rectangle(
            x1, y1, x2, y1 + 34,
            fill="#E1F5FE", outline="#29B6F6", width=1.5, tags="victory_banner"
        )

        self.canvas.create_text(
            (x1 + x2) / 2.0,
            y1 + 17,
            text="FELICITACIONES - TORRE COMPLETADA",
            font=("TkDefaultFont", 11, "bold"),
            fill="#01579B",
            tags="victory_banner",
        )

        min_moves = (2 ** self.num_disks) - 1
        detail = f"Movimientos realizados: {self.move_count} (Minimo ideal: {min_moves})"
        self.canvas.create_text(
            (x1 + x2) / 2.0,
            y1 + 66,
            text=detail,
            font=("TkDefaultFont", 10, "bold"),
            fill=self.text_ink,
            tags="victory_banner",
        )
        self.canvas.create_text(
            (x1 + x2) / 2.0,
            y1 + 92,
            text="El pinguino celebro en la Antartida: todos los discos estan en C.",
            font=("TkDefaultFont", 9),
            fill="#5E35B1",
            tags="victory_banner",
        )

        btn_x1 = (x1 + x2) / 2.0 - 65
        btn_y1 = y1 + 112
        btn_x2 = (x1 + x2) / 2.0 + 65
        btn_y2 = y1 + 138
        btn_rect = self.canvas.create_rectangle(
            btn_x1, btn_y1, btn_x2, btn_y2,
            fill=self.accent_rose, outline="#AD1457", width=1.5, tags="victory_banner"
        )
        btn_txt = self.canvas.create_text(
            (btn_x1 + btn_x2) / 2.0,
            (btn_y1 + btn_y2) / 2.0,
            text="Jugar de Nuevo",
            font=("TkDefaultFont", 9, "bold"),
            fill="white",
            tags="victory_banner",
        )
        self.canvas.tag_bind(btn_rect, "<Button-1>", lambda e: self.prepare_session())
        self.canvas.tag_bind(btn_txt, "<Button-1>", lambda e: self.prepare_session())

    def _trigger_victory_celebration(self):
        if self.victory_shown:
            return
        self.victory_shown = True
        self.celebrate_hop = 22.0
        self._spawn_confetti()
        self._play_victory_fanfare()
        self._redraw_frame()

    def _start_ambient_loop(self):
        def tick():
            w_can = max(self.canvas.winfo_width(), 760)
            h_can = max(self.canvas.winfo_height(), 450)
            base_y = self._get_base_y()

            self.aurora_phase += 0.06
            for c in self.clouds:
                c["x"] += c["speed"]
                if c["x"] > w_can + 50:
                    c["x"] = -45.0

            for sf in self.snowflakes:
                sf["sway"] += sf["speed_sway"]
                sf["x"] += math.sin(sf["sway"]) * 0.75
                sf["y"] += sf["vy"]
                if sf["x"] < 0:
                    sf["x"] = w_can - 5.0
                elif sf["x"] > w_can:
                    sf["x"] = 5.0
                if sf["y"] > base_y + 12:
                    sf["x"] = random.uniform(15.0, max(120.0, w_can - 15.0))
                    sf["y"] = random.uniform(-25.0, -5.0)

            self._update_confetti()

            self.tail_phase += 0.30
            if self.celebrate_hop > 0:
                self.celebrate_hop = max(0.0, self.celebrate_hop - 2.0)

            self.blink_timer += 1
            if not self.is_blinking and self.blink_timer > 70:
                self.is_blinking = True
                self.blink_timer = 0
            elif self.is_blinking and self.blink_timer > 4:
                self.is_blinking = False
                self.blink_timer = 0

            if not self.is_animating and not self.dragging_with_mouse:
                self._redraw_frame()

            self.ambient_id = self.root.after(42, tick)

        self.ambient_id = self.root.after(42, tick)

    def _redraw_frame(self):
        self.char_y = self._get_base_y() - 5
        self.draw_scenery_and_towers()
        hop_total = max(self.current_hop, self.celebrate_hop)
        self.draw_character(
            self.char_x,
            self.char_y,
            hop_height=hop_total,
            carrying=self.carrying_disk is not None,
        )
        self._draw_confetti()
        self._draw_victory_banner()

    def _bind_mouse_events(self):
        self.canvas.bind("<ButtonPress-1>", self._on_mouse_down)
        self.canvas.bind("<B1-Motion>", self._on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_mouse_up)

    def _nearest_tower_to_x(self, x):
        rod_x = self._get_rod_x()
        return min(rod_x.keys(), key=lambda name: abs(rod_x[name] - x))

    def _on_mouse_down(self, event):
        if self.is_animating or self.auto_mode:
            return

        if self.carrying_disk is not None and not self.dragging_with_mouse:
            dst = self._nearest_tower_to_x(event.x)
            self.tower_var.set(dst)
            self.manual_drop_disk()
            return

        clicked = self.canvas.find_overlapping(event.x - 2, event.y - 2, event.x + 2, event.y + 2)
        target_disk = None
        for item_id in reversed(clicked):
            for disk_size, parts in self.disk_items.items():
                if item_id in parts:
                    src_tower = self.disk_to_tower.get(disk_size)
                    if src_tower and self.towers[src_tower] and self.towers[src_tower][-1] == disk_size:
                        target_disk = disk_size
                        break
            if target_disk is not None:
                break

        if target_disk is None:
            near_tower = self._nearest_tower_to_x(event.x)
            self.select_and_go_tower(near_tower)
            return

        src_tower = self.disk_to_tower[target_disk]
        self.tower_var.set(src_tower)
        self.carrying_disk = self.towers[src_tower].pop()
        self.disk_to_tower.pop(self.carrying_disk, None)
        self.carrying_from = src_tower
        self.dragging_with_mouse = True
        self.celebrate_hop = 11.0
        self._play_tone(580, 55)

        self._update_mouse_drag_visuals(event.x, event.y)
        self.status_lbl.config(
            text=f"Arrastrando disco 3D {self.carrying_disk} desde Torre {src_tower}... Suelta sobre otra torre."
        )

    def _on_mouse_drag(self, event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return
        self._update_mouse_drag_visuals(event.x, event.y)

    def _update_mouse_drag_visuals(self, mx, my):
        w_canvas = max(self.canvas.winfo_width(), 760)
        clamped_x = max(45.0, min(w_canvas - 45.0, float(mx)))
        nearest = self._nearest_tower_to_x(clamped_x)
        self.tower_var.set(nearest)
        self.hover_tower = nearest

        dx = (clamped_x - 38.0) - self.char_x
        if abs(dx) > 1.0:
            self.hop_phase += abs(dx) * 0.10
            self.char_x = max(35.0, min(w_canvas - 35.0, clamped_x - 38.0))
        hop = abs(math.sin(self.hop_phase)) * 18.0

        self.draw_scenery_and_towers(floating_x=clamped_x, floating_y=float(my))
        self.draw_character(self.char_x, self.char_y, hop_height=hop, carrying=True)
        self._draw_confetti()
        self._draw_victory_banner()

    def _on_mouse_up(self, event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return

        dst = self._nearest_tower_to_x(event.x)
        self.tower_var.set(dst)
        self.hover_tower = None
        disk = self.carrying_disk
        src = self.carrying_from

        self.dragging_with_mouse = False
        self.carrying_disk = None
        self.carrying_from = None
        self.lifted_height = 0.0

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self.towers[src].append(disk)
            self.current_hop = 0.0
            self.celebrate_hop = 6.0
            self._play_tone(240, 120)
            self._redraw_frame()
            self.status_lbl.config(
                text=f"No permitido: el disco {disk} es mas grande que el disco {self.towers[dst][-1]} en Torre {dst}."
            )
            return

        self.towers[dst].append(disk)
        if src != dst:
            self.move_count += 1
            self._play_tone(740, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Mouse Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado con el mouse en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} soltado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def open_user_manual(self):
        win = tk.Toplevel(self.root)
        win.title("Manual de Usuario - Torres de Hanoi 3D Antartida")
        win.geometry("560x540")
        win.configure(bg="#F2FAFF")

        tk.Label(
            win,
            text="Manual de Usuario - Torres de Hanoi 3D",
            font=("TkDefaultFont", 13, "bold"),
            bg="#DCEEFB",
            fg="#1B4965",
            pady=10,
        ).pack(fill="x")

        txt_frame = tk.Frame(win, bg="#F2FAFF", padx=14, pady=10)
        txt_frame.pack(fill="both", expand=True)

        scroll = tk.Scrollbar(txt_frame, orient="vertical")
        text_box = tk.Text(
            txt_frame,
            wrap="word",
            font=("TkDefaultFont", 9),
            bg="#F7FCFF",
            fg=self.text_ink,
            padx=10,
            pady=10,
            yscrollcommand=scroll.set,
        )
        scroll.config(command=text_box.yview)

        manual_content = (
            "1. OBJETIVO DEL JUEGO\n"
            "Trasladar todos los discos cilindricos 3D (de 1 hasta 20) desde la Torre A hasta la Torre C:\n"
            "- Solo se puede mover un disco a la vez (el disco superior de cada torre).\n"
            "- Nunca se puede colocar un disco grande encima de uno mas pequeno.\n"
            "- El minimo de movimientos es (2^n) - 1.\n\n"
            "2. TEMATICA ANTARTICA Y PINGUINO 3D\n"
            "- Disfruta de aurora boreal, copos de nieve, icebergs 3D, discos cilindricos y un pinguino 3D animado.\n"
            "- Usa Musica: ON/OFF y Sonido: ON/OFF cuando quieras.\n\n"
            "3. MOVER CON EL MOUSE Y CONTROLES\n"
            "- Arrastra el disco superior de una torre con el clic izquierdo y sueltalo en otra torre.\n"
            "- Usa Auto, Siguiente Paso, Reiniciar o los botones de desplazamiento y modo manual.\n\n"
            "4. CELEBRACION FINAL\n"
            "- Al completar la Torre C aparecen el mensaje de felicitacion, confeti y fanfarria."
        )

        text_box.insert("1.0", manual_content)
        text_box.config(state="disabled")

        scroll.pack(side="right", fill="y")
        text_box.pack(side="left", fill="both", expand=True)

        tk.Button(
            win,
            text="Cerrar",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_rose,
            fg="white",
            relief="flat",
            padx=14,
            pady=5,
            command=win.destroy,
        ).pack(pady=(0, 10))

    def _schedule(self, delay_ms, callback):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
        self.job_id = self.root.after(max(1, int(delay_ms)), callback)

    def on_disk_change(self):
        if not self.is_animating:
            self.prepare_session()

    def _get_rod_x(self):
        w = self.canvas.winfo_width()
        if w < 200:
            w = 760
        return {"A": w * 0.22, "B": w * 0.50, "C": w * 0.78}

    def _get_base_y(self):
        h = self.canvas.winfo_height()
        if h < 200:
            h = 450
        return h - 78

    def _get_rod_top_y(self):
        return 92

    def _get_disk_metrics(self):
        avail_h = max(140, self._get_base_y() - self._get_rod_top_y() - 18)
        slot_h = avail_h / max(1, self.num_disks)
        disk_h = max(7.0, min(23.0, slot_h * 0.78))
        gap = max(1.0, min(3.0, slot_h * 0.18))
        return disk_h, gap

    def draw_scenery_and_towers(self, floating_x=None, floating_y=None):
        self.canvas.delete("scenery")
        self.canvas.delete("disk")
        self.disk_items.clear()
        self.disk_to_tower.clear()

        w = max(self.canvas.winfo_width(), 760)
        h = max(self.canvas.winfo_height(), 450)
        base_y = self._get_base_y()
        rod_top_y = self._get_rod_top_y()
        rod_x = self._get_rod_x()

        # Cielo polar pastel y aurora boreal animada
        wave1 = math.sin(self.aurora_phase) * 8.0
        wave2 = math.cos(self.aurora_phase * 0.8 + 1.2) * 7.0
        self.canvas.create_polygon(
            0, 18 + wave1,
            w * 0.35, 34 - wave2,
            w * 0.70, 16 + wave1,
            w, 30 - wave2,
            w, 68 - wave1,
            w * 0.65, 52 + wave2,
            w * 0.30, 68 - wave1,
            0, 54 + wave2,
            fill="#D5F5F0", outline="", tags="scenery"
        )
        self.canvas.create_polygon(
            w * 0.12, 26 - wave2,
            w * 0.48, 12 + wave1,
            w * 0.85, 28 - wave2,
            w, 22 + wave1,
            w, 46 - wave2,
            w * 0.78, 52 + wave1,
            w * 0.42, 36 - wave2,
            w * 0.10, 48 + wave1,
            fill="#E8D8FA", outline="", tags="scenery"
        )

        # Icebergs y montanas nevadas 3D al fondo
        horizon_y = base_y - 4
        icebergs = [
            (w * 0.08, horizon_y, 75, 86, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (w * 0.36, horizon_y, 65, 68, "#D4EFFA", "#A3D7F0", "#F2FBFF"),
            (w * 0.65, horizon_y, 82, 78, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (w * 0.90, horizon_y, 70, 92, "#C2E4F5", "#8BC7E6", "#EBF8FF"),
        ]
        for ix, iy, iw, ih, front_ice, side_ice, hi_ice in icebergs:
            peak_x = ix + math.sin(self.aurora_phase * 0.5 + ix * 0.01) * 2.5
            peak_y = iy - ih
            # Cara derecha sombreada del iceberg 3D
            self.canvas.create_polygon(
                peak_x, peak_y,
                ix + iw * 0.58, iy,
                ix, iy,
                fill=side_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Cara frontal iluminada del iceberg 3D
            self.canvas.create_polygon(
                peak_x, peak_y,
                ix, iy,
                ix - iw * 0.56, iy,
                fill=front_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Reflejo nevado en la cumbre
            self.canvas.create_polygon(
                peak_x, peak_y + 4,
                peak_x + iw * 0.12, peak_y + ih * 0.32,
                peak_x - iw * 0.14, peak_y + ih * 0.30,
                fill=hi_ice, outline="", tags="scenery"
            )

        # Nubes polares esponjosas flotantes
        for c in self.clouds:
            cx, cy, sc = c["x"], c["y"], c["scale"]
            self.canvas.create_oval(cx - 26 * sc, cy - 11 * sc, cx + 10 * sc, cy + 13 * sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(cx - 8 * sc, cy - 18 * sc, cx + 22 * sc, cy + 11 * sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(cx + 10 * sc, cy - 9 * sc, cx + 35 * sc, cy + 13 * sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")

        # Copos de nieve animados cayendo
        for sf in self.snowflakes:
            sx = (sf["x"] / 760.0) * w if w != 760 else sf["x"]
            sy = sf["y"]
            r = sf["r"]
            self.canvas.create_oval(
                sx - r, sy - r, sx + r, sy + r,
                fill="#FFFFFF", outline="#B3E5FC", width=0.8, tags="scenery"
            )

        # Banquisa / suelo nevado antartico en perspectiva 3D
        self.canvas.create_rectangle(0, base_y + 10, w, h, fill="#E3F4FC", outline="", tags="scenery")
        self.canvas.create_line(0, base_y + 10, w, base_y + 10, fill="#81D4FA", width=2, tags="scenery")

        # Base principal de hielo 3D (bloque frontal + cara superior nevada)
        bx1, bx2 = w * 0.07, w * 0.93
        self.canvas.create_rectangle(
            bx1, base_y + 6, bx2, base_y + 18,
            fill="#89C4E1", outline="#1B4965", width=1, tags="scenery"
        )
        self.canvas.create_polygon(
            bx1 + 10, base_y - 4,
            bx2 - 10, base_y - 4,
            bx2, base_y + 6,
            bx1, base_y + 6,
            fill="#F2FBFF", outline="#4FC3F7", width=1.5, tags="scenery"
        )

        # Varillas cilindricas 3D polares
        for name, x in rod_x.items():
            is_sel = name == self.tower_var.get()
            is_hover = name == self.hover_tower
            main_col = "#9575CD" if is_hover else ("#7E57C2" if is_sel else "#81D4FA")
            shade_col = "#5E35B1" if is_hover else ("#512DA8" if is_sel else "#4FC3F7")
            hi_col = "#EDE7F6" if (is_hover or is_sel) else "#E1F5FE"

            # Sombra eliptica en la base para cada torre
            self.canvas.create_oval(
                x - 28, base_y - 1, x + 28, base_y + 10,
                fill="#A8D5E8", outline="", tags="scenery"
            )
            # Base cilindrica de la varilla
            self.canvas.create_oval(
                x - 6, base_y - 1, x + 6, base_y + 5,
                fill=shade_col, outline="#1B4965", width=1.1, tags="scenery"
            )
            # Cuerpo cilindrico de la varilla
            self.canvas.create_rectangle(
                x - 6, rod_top_y, x + 6, base_y + 2,
                fill=main_col, outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_rectangle(
                x + 1, rod_top_y, x + 6, base_y + 2,
                fill=shade_col, outline="", tags="scenery"
            )
            self.canvas.create_line(
                x - 3, rod_top_y + 2, x - 3, base_y,
                fill=hi_col, width=2, tags="scenery"
            )
            # Remate superior esferico 3D (cristalito de hielo/rosa pastel)
            self.canvas.create_oval(
                x - 8, rod_top_y - 9, x + 8, rod_top_y + 6,
                fill="#F48FB1" if not (is_sel or is_hover) else "#FF80AB",
                outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_oval(
                x - 5, rod_top_y - 7, x - 1, rod_top_y - 3,
                fill="#FFFFFF", outline="", tags="scenery"
            )
            self.canvas.create_text(
                x,
                base_y + 30,
                text=f"Torre {name}",
                font=("TkDefaultFont", 10, "bold"),
                fill="#5E35B1" if (is_sel or is_hover) else self.text_ink,
                tags="scenery",
            )

        disk_h, gap = self._get_disk_metrics()
        for name, stack in self.towers.items():
            x = rod_x[name]
            for level, disk_size in enumerate(stack):
                self.disk_to_tower[disk_size] = name
                self._create_3d_disk(disk_size, x, base_y, level, disk_h, gap)

        if self.carrying_disk is not None:
            sel_x = rod_x[self.tower_var.get()] if floating_x is None else floating_x
            fy = (
                max(22.0, rod_top_y - 26 - self.lifted_height * 0.4)
                if floating_y is None
                else max(18.0, min(base_y - disk_h - 6, floating_y - disk_h / 2))
            )
            self._create_floating_3d_disk(self.carrying_disk, sel_x, fy, disk_h)

    def _disk_coords(self, disk_size, center_x, base_y, level, disk_h=23.0, gap=3.0):
        max_w = 162
        min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            ratio = (disk_size - 1) / (self.num_disks - 1)
            width = min_w + ratio * (max_w - min_w)

        y2 = base_y - (level * (disk_h + gap))
        y1 = y2 - disk_h
        x1 = center_x - width / 2
        x2 = center_x + width / 2
        return x1, y1, x2, y2

    def _paint_3d_disk_box(self, x1, y1, x2, y2, disk_size, is_floating=False):
        """Dibuja un disco cilindrico 3D en perspectiva isometrica con tapa superior, cuerpo y sombra."""
        front_col, shade_col, top_col = self.disk_3d_palette[(disk_size - 1) % len(self.disk_3d_palette)]
        h_box = max(5.0, y2 - y1)
        w_box = max(20.0, x2 - x1)
        cx = (x1 + x2) / 2.0

        ry = min(6.5, max(2.2, h_box * 0.30))
        body_top = y1 + ry * 0.45
        body_bot = y2 - ry * 0.45
        if body_bot <= body_top + 1.5:
            body_top = y1 + 1.0
            body_bot = y2 - 1.0

        outline_col = "#5E35B1" if is_floating else "#1B4965"
        outline_w = 1.8 if (is_floating or self.num_disks <= 12) else 1.1

        # 1. Sombra proyectada debajo del cilindro 3D
        shadow_offset = 6.0 if is_floating else 2.5
        shadow_id = self.canvas.create_oval(
            x1 + 3, body_bot + shadow_offset - ry * 0.4,
            x2 + 4, body_bot + shadow_offset + ry * 1.1,
            fill="#B7DDF0", outline="", tags="disk"
        )

        # 2. Base curva inferior del cilindro (elipse)
        bot_oval_id = self.canvas.create_oval(
            x1, body_bot - ry,
            x2, body_bot + ry,
            fill=shade_col, outline=outline_col, width=outline_w, tags="disk"
        )

        # 3. Cuerpo lateral del cilindro 3D
        body_rect_id = self.canvas.create_rectangle(
            x1, body_top,
            x2, body_bot,
            fill=front_col, outline="", tags="disk"
        )
        shade_rect_id = self.canvas.create_rectangle(
            cx + w_box * 0.14, body_top,
            x2, body_bot,
            fill=shade_col, outline="", tags="disk"
        )
        spec_rect_id = self.canvas.create_rectangle(
            x1 + w_box * 0.14, body_top,
            x1 + w_box * 0.25, body_bot,
            fill=top_col, outline="", tags="disk"
        )
        left_edge = self.canvas.create_line(
            x1, body_top, x1, body_bot,
            fill=outline_col, width=outline_w, tags="disk"
        )
        right_edge = self.canvas.create_line(
            x2, body_top, x2, body_bot,
            fill=outline_col, width=outline_w, tags="disk"
        )

        # 4. Cara superior eliptica iluminada (tapa 3D del disco)
        top_oval_id = self.canvas.create_oval(
            x1, body_top - ry,
            x2, body_top + ry,
            fill=top_col, outline=outline_col, width=outline_w, tags="disk"
        )

        # 5. Orificio central 3D por donde pasa la varilla
        hole_rx = min(10.0, w_box * 0.14)
        hole_ry = max(1.2, ry * 0.42)
        hole_id = self.canvas.create_oval(
            cx - hole_rx, body_top - hole_ry,
            cx + hole_rx, body_top + hole_ry,
            fill=shade_col, outline=outline_col, width=1.0, tags="disk"
        )

        txt_id = None
        if h_box >= 11:
            font_sz = 8 if h_box >= 16 else 7
            txt_y = max(body_top + ry * 0.55, (body_top + body_bot) / 2.0 + 1.0)
            txt_id = self.canvas.create_text(
                cx,
                txt_y,
                text=str(disk_size),
                font=("TkDefaultFont", font_sz, "bold"),
                fill="#243B53",
                tags="disk",
            )
        return (
            body_rect_id,
            bot_oval_id,
            shade_rect_id,
            spec_rect_id,
            left_edge,
            right_edge,
            top_oval_id,
            hole_id,
            shadow_id,
            txt_id,
        )

    def _create_3d_disk(self, disk_size, center_x, base_y, level, disk_h, gap):
        x1, y1, x2, y2 = self._disk_coords(disk_size, center_x, base_y, level, disk_h, gap)
        self.disk_items[disk_size] = self._paint_3d_disk_box(x1, y1, x2, y2, disk_size, is_floating=False)

    def _create_floating_3d_disk(self, disk_size, center_x, y1, disk_h):
        max_w = 162
        min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            ratio = (disk_size - 1) / (self.num_disks - 1)
            width = min_w + ratio * (max_w - min_w)
        x1 = center_x - width / 2
        x2 = center_x + width / 2
        y2 = y1 + disk_h
        self.disk_items[disk_size] = self._paint_3d_disk_box(x1, y1, x2, y2, disk_size, is_floating=True)

    def draw_character(self, x, y, hop_height=0.0, carrying=False):
        """Dibuja un pinguino 3D bien bonis y animado con gorrito pastel, bufanda y aletas."""
        self.canvas.delete("character")
        py = y - hop_height - self.lifted_height
        squash = max(0.0, 1.0 - hop_height / 24.0) * 2.2
        waddle = math.sin(self.hop_phase * 2.2) * 3.5
        flap = math.sin(self.tail_phase * 1.4) * (10.0 if carrying else 5.5)

        # 1. Sombra eliptica en la nieve
        shadow_rx = max(12.0, 21.0 - hop_height * 0.35)
        self.canvas.create_oval(
            x - shadow_rx, y + 14, x + shadow_rx, y + 22,
            fill="#A8D5E8", outline="", tags="character"
        )

        # 2. Patitas anaranjadas 3D animadas
        foot_lift = min(5.0, hop_height * 0.28)
        self.canvas.create_oval(
            x - 14 - waddle, py + 11 - foot_lift,
            x - 2 - waddle, py + 19 - foot_lift,
            fill="#FFA726", outline="#E65100", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            x + 3 + waddle, py + 11 - foot_lift,
            x + 15 + waddle, py + 19 - foot_lift,
            fill="#FFB74D", outline="#E65100", width=1.3, tags="character"
        )

        # 3. Cuerpo 3D redondeado del pinguino (sombra azul noche + cuerpo + barriguita crema/blanca)
        bx1 = x - 16 - squash * 0.4
        by1 = py - 14 + squash * 0.5
        bx2 = x + 16 + squash * 0.4
        by2 = py + 13

        # Profundidad 3D lateral
        self.canvas.create_oval(
            bx1 + 2, by1 + 1, bx2 + 3, by2 + 1,
            fill="#1A2B42", outline="", tags="character"
        )
        self.canvas.create_oval(
            bx1, by1, bx2, by2,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Barriguita 3D suave
        self.canvas.create_oval(
            x - 10, py - 8, x + 11, py + 11,
            fill="#F7FCFF", outline="#B0BEC5", width=1.0, tags="character"
        )
        # Brillo lateral en el lomo del pinguino
        self.canvas.create_oval(
            bx1 + 2, by1 + 3, bx1 + 8, by2 - 4,
            fill="#4A6572", outline="", tags="character"
        )

        # 4. Bufanda pastel bonis con colita que ondea
        self.canvas.create_oval(
            x - 14, py - 15, x + 14, py - 8,
            fill="#FF80AB", outline="#AD1457", width=1.3, tags="character"
        )
        self.canvas.create_polygon(
            x - 9, py - 11,
            x - 19, py - 4 + flap * 0.35,
            x - 11, py - 2 + flap * 0.35,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # 5. Cabeza 3D tierna del pinguino
        head_bob = math.sin(self.tail_phase * 0.9) * 1.4
        hx = x + 2
        hy = py - 24 + head_bob

        self.canvas.create_oval(
            hx - 14, hy - 12, hx + 15, hy + 11,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Carita clara en forma de corazon/ovalada
        self.canvas.create_oval(
            hx - 9, hy - 7, hx + 12, hy + 9,
            fill="#FFFFFF", outline="", tags="character"
        )

        # Gorrito pastel con pompón
        self.canvas.create_polygon(
            hx - 13, hy - 7,
            hx + 1, hy - 23,
            hx + 13, hy - 7,
            fill="#BA68C8", outline="#6A1B9A", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            hx - 14, hy - 10, hx + 14, hy - 5,
            fill="#F8BBD0", outline="#AD1457", width=1.1, tags="character"
        )
        self.canvas.create_oval(
            hx - 3, hy - 27, hx + 5, hy - 19,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # Mejillas rosadas bien bonis
        self.canvas.create_oval(
            hx - 8, hy + 0, hx - 3, hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )
        self.canvas.create_oval(
            hx + 7, hy + 0, hx + 12, hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )

        # Ojos brillantes con parpadeo
        if self.is_blinking:
            self.canvas.create_line(hx - 6, hy - 2, hx - 1, hy - 2, fill="#102030", width=1.6, tags="character")
            self.canvas.create_line(hx + 4, hy - 2, hx + 9, hy - 2, fill="#102030", width=1.6, tags="character")
        else:
            self.canvas.create_oval(hx - 6, hy - 5, hx - 1, hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(hx - 5, hy - 4, hx - 3, hy - 2, fill="#FFFFFF", outline="", tags="character")
            self.canvas.create_oval(hx + 4, hy - 5, hx + 9, hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(hx + 5, hy - 4, hx + 7, hy - 2, fill="#FFFFFF", outline="", tags="character")

        # Piquito anaranjado 3D
        self.canvas.create_polygon(
            hx - 2, hy + 1,
            hx + 6, hy + 1,
            hx + 2, hy + 6,
            fill="#FF9800", outline="#E65100", width=1.1, tags="character"
        )

        # 6. Aletas 3D animadas (se levantan mas si lleva un disco o celebra)
        if carrying or self.celebrate_hop > 2.0:
            left_tip_y = py - 22 - flap * 0.4
            right_tip_y = py - 24 + flap * 0.4
        else:
            left_tip_y = py + 5 + flap * 0.6
            right_tip_y = py + 5 - flap * 0.6

        # Aleta izquierda
        self.canvas.create_polygon(
            x - 14, py - 7,
            x - 25, left_tip_y,
            x - 13, py + 4,
            fill="#2C3E50", outline="#102030", width=1.3, tags="character"
        )
        # Aleta derecha
        self.canvas.create_polygon(
            x + 14, py - 7,
            x + 25, right_tip_y,
            x + 13, py + 4,
            fill="#37474F", outline="#102030", width=1.3, tags="character"
        )

    def nudge_character(self, dx):
        if self.is_animating:
            return
        w = max(self.canvas.winfo_width(), 760)
        self.char_x = max(35.0, min(w - 35.0, self.char_x + dx))
        self.current_hop = 12.0
        self.celebrate_hop = 9.0
        self._play_tone(520, 40)
        self._redraw_frame()
        self._schedule(140, lambda: setattr(self, "current_hop", 0.0))

    def adjust_lift(self, dy):
        if self.is_animating:
            return
        self.lifted_height = max(0.0, min(90.0, self.lifted_height + dy))
        self.current_hop = 7.0
        self._play_tone(600, 40)
        self._redraw_frame()
        self._schedule(120, lambda: setattr(self, "current_hop", 0.0))

    def select_and_go_tower(self, tower_name):
        if self.is_animating:
            return
        self.tower_var.set(tower_name)
        rod_x = self._get_rod_x()
        self.char_x = rod_x[tower_name] - 38
        self.current_hop = 15.0
        self.celebrate_hop = 11.0
        self._play_tone(560, 45)
        self._redraw_frame()
        self._schedule(160, lambda: setattr(self, "current_hop", 0.0))

    def manual_pick_disk(self):
        if self.is_animating or self.auto_mode:
            return
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Ya tienes un disco levantado. Usa 'Soltar en Torre' o suelta el mouse.")
            return
        t_name = self.tower_var.get()
        if not self.towers[t_name]:
            self.status_lbl.config(text=f"La Torre {t_name} no tiene discos para tomar.")
            self._play_tone(260, 90)
            return

        self.carrying_disk = self.towers[t_name].pop()
        self.carrying_from = t_name
        self.celebrate_hop = 11.0
        self._play_tone(620, 60)
        self._redraw_frame()
        self.status_lbl.config(
            text=f"Disco {self.carrying_disk} tomado de Torre {t_name}. Elige torre destino y pulsa 'Soltar en Torre'."
        )

    def manual_drop_disk(self):
        if self.is_animating or self.auto_mode or self.carrying_disk is None:
            return
        dst = self.tower_var.get()
        disk = self.carrying_disk
        src = self.carrying_from

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self._play_tone(240, 120)
            self.status_lbl.config(
                text=f"Movimiento no valido: no puedes poner el disco {disk} sobre el disco {self.towers[dst][-1]}."
            )
            return

        self.towers[dst].append(disk)
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0

        if src != dst:
            self.move_count += 1
            self._play_tone(760, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Manual Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado manualmente en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} colocado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def hanoi_recursivo(self, n, origen, auxiliar, destino):
        if n == 1:
            self.moves_queue.append((1, origen, destino))
            return
        self.hanoi_recursivo(n - 1, origen, destino, auxiliar)
        self.moves_queue.append((n, origen, destino))
        self.hanoi_recursivo(n - 1, auxiliar, origen, destino)

    def _clear_trace_inner(self):
        for widget in self.trace_inner.winfo_children():
            widget.destroy()
        self.trace_cards.clear()

    def _add_trace_card(self, step_num, desc, a_txt, b_txt, c_txt, highlight=False):
        card_bg = "#B3E5FC" if highlight else ("#F0F9FF" if step_num % 2 == 1 else "#FFFFFF")
        border_fg = "#0288D1" if highlight else "#90CAF9"

        card = tk.Frame(
            self.trace_inner,
            bg=card_bg,
            padx=8,
            pady=5,
            highlightbackground=border_fg,
            highlightthickness=1,
        )
        card.pack(fill="x", pady=2)

        title_lbl = tk.Label(
            card,
            text=f"Paso {step_num}: {desc}" if step_num > 0 else f"Inicio: {desc}",
            font=("TkDefaultFont", 9, "bold"),
            bg=card_bg,
            fg=self.text_ink,
            anchor="w",
        )
        title_lbl.pack(fill="x")

        towers_lbl = tk.Label(
            card,
            text=f"A:{a_txt} | B:{b_txt} | C:{c_txt}",
            font=("TkFixedFont", 8),
            bg=card_bg,
            fg="#334E68",
            anchor="w",
            wraplength=310,
            justify="left",
        )
        towers_lbl.pack(fill="x")
        self.trace_cards.append((card, title_lbl, towers_lbl))
        return card

    def _fmt_stack(self, stack):
        if len(stack) <= 8:
            return str(stack)
        return f"[{stack[0]}..{stack[-1]} ({len(stack)}d)]"

    def _init_trace_view(self):
        self._clear_trace_inner()
        self.active_trace_idx = 0

        if self.num_disks <= 7:
            sim = {
                "A": list(range(self.num_disks, 0, -1)),
                "B": [],
                "C": [],
            }
            self.trace_steps = [
                {
                    "step": 0,
                    "desc": "Estado inicial",
                    "A": self._fmt_stack(sim["A"]),
                    "B": self._fmt_stack(sim["B"]),
                    "C": self._fmt_stack(sim["C"]),
                }
            ]
            for idx, (disk, src, dst) in enumerate(self.moves_queue, start=1):
                sim[dst].append(sim[src].pop())
                self.trace_steps.append(
                    {
                        "step": idx,
                        "desc": f"Disco {disk}: {src} -> {dst}",
                        "A": self._fmt_stack(sim["A"]),
                        "B": self._fmt_stack(sim["B"]),
                        "C": self._fmt_stack(sim["C"]),
                    }
                )
            for idx, item in enumerate(self.trace_steps):
                self._add_trace_card(
                    item["step"], item["desc"], item["A"], item["B"], item["C"], highlight=(idx == 0)
                )
        else:
            total_moves = (2 ** self.num_disks) - 1
            self.trace_steps = []
            self._add_trace_card(
                0,
                f"Inicio ({self.num_disks} discos, min {total_moves} pasos)",
                self._fmt_stack(self.towers["A"]),
                "[]",
                "[]",
                highlight=True,
            )

    def _highlight_trace_step(self, step_num, disk=None, src=None, dst=None):
        if self.num_disks <= 7 and 0 <= step_num < len(self.trace_cards):
            prev_idx = self.active_trace_idx
            if 0 <= prev_idx < len(self.trace_cards):
                p_card, p_t, p_w = self.trace_cards[prev_idx]
                p_bg = "#F0F9FF" if prev_idx % 2 == 1 else "#FFFFFF"
                p_card.config(bg=p_bg, highlightbackground="#90CAF9")
                p_t.config(bg=p_bg)
                p_w.config(bg=p_bg)

            card, t_lbl, w_lbl = self.trace_cards[step_num]
            card.config(bg="#B3E5FC", highlightbackground="#0288D1")
            t_lbl.config(bg="#B3E5FC")
            w_lbl.config(bg="#B3E5FC")
            self.active_trace_idx = step_num

            self.trace_inner.update_idletasks()
            frac = min(1.0, max(0.0, (step_num / max(1, len(self.trace_cards))) - 0.15))
            self.trace_canvas.yview_moveto(frac)
        elif disk is not None:
            if len(self.trace_cards) > 40:
                self._clear_trace_inner()
            self._add_trace_card(
                step_num,
                f"Disco {disk}: {src} -> {dst}",
                self._fmt_stack(self.towers["A"]),
                self._fmt_stack(self.towers["B"]),
                self._fmt_stack(self.towers["C"]),
                highlight=True,
            )
            self.trace_inner.update_idletasks()
            self.trace_canvas.yview_moveto(1.0)

    def _append_manual_trace_card(self, item):
        self._add_trace_card(
            item["step"],
            item["desc"],
            self._fmt_stack(item["A"]),
            self._fmt_stack(item["B"]),
            self._fmt_stack(item["C"]),
            highlight=True,
        )
        self.trace_inner.update_idletasks()
        self.trace_canvas.yview_moveto(1.0)

    def prepare_session(self):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
            self.job_id = None

        self.auto_mode = False
        self.is_animating = False
        self.victory_shown = False
        self.confetti_particles.clear()
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.current_hop = 0.0
        self.celebrate_hop = 10.0
        self.hover_tower = None
        self.manual_history.clear()
        self.auto_btn.config(text="Auto", bg=self.accent_rose)

        try:
            n = int(self.disk_var.get())
            n = max(1, min(20, n))
        except ValueError:
            n = 3
        self.disk_var.set(n)
        self.num_disks = n

        self.towers = {
            "A": list(range(self.num_disks, 0, -1)),
            "B": [],
            "C": [],
        }
        self.moves_queue.clear()
        self.hanoi_recursivo(self.num_disks, "A", "B", "C")
        self.move_count = 0

        total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: 0 / {total_moves}")
        self.status_lbl.config(
            text=f"Listo en la Antartida con {self.num_disks} discos 3D (minimo {total_moves} pasos)."
        )
        self.step_btn.config(state="normal")
        self.disk_spin.config(state="normal")

        self._init_trace_view()

        self.root.update_idletasks()
        rod_x = self._get_rod_x()
        self.char_x = rod_x[self.tower_var.get()] - 38
        self._redraw_frame()

    def toggle_auto(self):
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Primero suelta el disco que llevas.")
            return

        if self.auto_mode:
            self.auto_mode = False
            self.auto_btn.config(text="Auto", bg=self.accent_rose)
            if not self.is_animating and self.moves_queue:
                self.step_btn.config(state="normal")
            return

        if not self.moves_queue and self.move_count > 0:
            self.prepare_session()

        self.auto_mode = True
        self.auto_btn.config(text="Pausar", bg="#D81B60")
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        if not self.is_animating:
            self.run_single_step()

    def run_single_step(self):
        if self.is_animating or not self.moves_queue or self.carrying_disk is not None:
            return

        self.is_animating = True
        self.victory_shown = False
        self.lifted_height = 0.0
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        disk, src, dst = self.moves_queue.pop(0)
        self.move_count += 1
        total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {total_moves}")
        self.status_lbl.config(
            text=f"Paso {self.move_count}: El pinguino 3D lleva el disco {disk} de {src} a {dst}..."
        )
        self._highlight_trace_step(self.move_count, disk=disk, src=src, dst=dst)

        self._hop_to_tower(src, lambda: self._hop_carry_to_tower(disk, src, dst))

    def _anim_steps_and_delay(self):
        if self.auto_mode and self.num_disks >= 9:
            return 3, max(1, int(self.speed_var.get() / 80))
        if self.auto_mode and self.num_disks >= 6:
            return 6, max(4, int(self.speed_var.get() / 45))
        return 14, max(12, int(self.speed_var.get() / 30))

    def _hop_to_tower(self, tower_name, on_arrived):
        self.hover_tower = tower_name
        rod_x = self._get_rod_x()
        target_x = rod_x[tower_name] - 38
        start_x = self.char_x
        steps, delay = self._anim_steps_and_delay()

        def frame(i):
            if i <= steps:
                t = i / steps
                self.char_x = start_x + (target_x - start_x) * t
                self.hop_phase += 0.42
                hop = abs(math.sin(t * math.pi * 3.0)) * 21.0
                self.current_hop = hop
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=hop, carrying=False)
                self._draw_confetti()
                self._schedule(delay, lambda: frame(i + 1))
            else:
                self.char_x = target_x
                self.current_hop = 0.0
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=0.0, carrying=False)
                self._draw_confetti()
                on_arrived()

        frame(0)

    def _hop_carry_to_tower(self, disk, src, dst):
        self.hover_tower = dst
        disk_h, gap = self._get_disk_metrics()
        rod_x = self._get_rod_x()
        base_y = self._get_base_y()

        src_level = len(self.towers[src]) - 1
        x1, y1, x2, _ = self._disk_coords(disk, rod_x[src], base_y, src_level, disk_h, gap)
        w = x2 - x1

        moved_disk = self.towers[src].pop()

        dest_cx = rod_x[dst]
        dest_level = len(self.towers[dst])
        _, dest_y1, _, _ = self._disk_coords(moved_disk, dest_cx, base_y, dest_level, disk_h, gap)

        carry_y = max(24.0, self._get_rod_top_y() - 24.0)
        steps, delay = self._anim_steps_and_delay()

        target_char_x = dest_cx - 38
        start_char_x = self.char_x
        start_cx = rod_x[src]

        def frame(i):
            if i <= steps:
                t = i / steps
                self.char_x = start_char_x + (target_char_x - start_char_x) * t
                self.hop_phase += 0.42
                hop = abs(math.sin(t * math.pi * 3.0)) * 22.0
                self.current_hop = hop

                if t < 0.35:
                    sub_t = t / 0.35
                    ncx = start_cx
                    ny1 = y1 + (carry_y - y1) * sub_t
                elif t < 0.75:
                    sub_t = (t - 0.35) / 0.40
                    ncx = start_cx + (dest_cx - start_cx) * sub_t
                    ny1 = carry_y
                else:
                    sub_t = (t - 0.75) / 0.25
                    ncx = dest_cx
                    ny1 = carry_y + (dest_y1 - carry_y) * sub_t

                self.draw_scenery_and_towers()
                self._paint_3d_disk_box(
                    ncx - w / 2, ny1, ncx + w / 2, ny1 + disk_h, moved_disk, is_floating=True
                )
                self.draw_character(self.char_x, self.char_y, hop_height=hop, carrying=True)
                self._draw_confetti()
                self._schedule(delay, lambda: frame(i + 1))
            else:
                self.towers[dst].append(moved_disk)
                self.hover_tower = None
                self.current_hop = 0.0
                self.celebrate_hop = 13.0
                self._play_tone(720, 50)
                self._redraw_frame()
                self.is_animating = False

                self.status_lbl.config(
                    text=f"Paso {self.move_count} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
                )

                if not self.moves_queue:
                    self.auto_mode = False
                    self.auto_btn.config(text="Auto", bg=self.accent_rose)
                    self.step_btn.config(state="disabled")
                    self.disk_spin.config(state="normal")
                    self._trigger_victory_celebration()
                    self.status_lbl.config(
                        text=f"Felicitaciones. Completado en {self.move_count} pasos."
                    )
                elif self.auto_mode:
                    pause_ms = 1 if self.num_disks >= 9 else max(60, int(self.speed_var.get() * 0.25))
                    self._schedule(pause_ms, self.run_single_step)
                else:
                    self.step_btn.config(state="normal")

        frame(0)


if __name__ == "__main__":
    root = tk.Tk()
    app = TorresHanoiPastel3D(root)
    root.mainloop()