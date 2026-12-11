import tkinter as tk
from tkinter import messagebox, ttk
import itertools
import math
import random


class FixtureApp:
    def __init__(self):
        self.teams = []  # Lista de nombres de equipos (únicos)
        self.matches = []  # Lista de tuplas: (equipo_local, equipo_visitante, jornada)
        self.results = {}  # {partido_index: (goles_l, goles_v)}
        self.last_registered_action = "Ninguna"

        # Ventana Principal Unificada
        self.root = tk.Tk()
        self.root.title("Fixture De Fútbol Y Estadísticas Del Torneo")
        self.root.geometry("1020x650")
        self.root.configure(bg="#f4f6f9")

        # Crear Layout de 3 Columnas/Paneles Principales
        self.setup_styles()
        self.create_left_panel()
        self.create_middle_panel()
        self.create_right_panel()
        self.create_status_bar()

        self.root.mainloop()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", rowheight=24, font=("Arial", 9))
        self.style.configure("Treeview.Heading", font=("Arial", 9, "bold"), background="#e0e0e0")
        self.style.configure("TNotebook", background="#f4f6f9")
        self.style.configure("TNotebook.Tab", font=("Arial", 9, "bold"), padding=[10, 4])

    def create_left_panel(self):
        # Panel Izquierdo: Inscripción de Equipos (Ancho aproximado 320px)
        left_frame = tk.LabelFrame(self.root, text=" Inscripción Y Gestión ", font=("Arial", 11, "bold"), bg="#f4f6f9",
                                   fg="#2c3e50", bd=2, relief=tk.GROOVE)
        left_frame.place(x=10, y=15, width=205, height=580)

        # Entrada nombre de equipo
        lbl_sub = tk.Label(left_frame, text="Nombre Del Equipo:", font=("Arial", 10, "bold"), bg="#f4f6f9",
                           fg="#34495e")
        lbl_sub.pack(anchor="w", padx=15, pady=(10, 2))

        self.entry_team = tk.Entry(left_frame, font=("Arial", 11), bd=1, relief=tk.SOLID)
        self.entry_team.pack(fill="x", padx=15, pady=5)

        # Botón Agregar Equipo
        btn_add = tk.Button(left_frame, text="Agregar Equipo", bg="#28a745", fg="white", font=("Arial", 9, "bold"),
                            command=self.add_team)
        btn_add.pack(fill="x", padx=15, pady=5)

        # Botón Eliminar Equipo
        btn_remove = tk.Button(left_frame, text="Eliminar Equipo", bg="#dc3545", fg="white", font=("Arial", 9, "bold"),
                               command=self.remove_team)
        btn_remove.pack(fill="x", padx=15, pady=5)

        # Botón Cargar Ejemplo
        btn_demo = tk.Button(left_frame, text="Cargar Ejemplo (6 Equipos)", bg="#17a2b8", fg="white",
                             font=("Arial", 9, "bold"), command=self.load_demo_data)
        btn_demo.pack(fill="x", padx=15, pady=5)

        # Lista de Equipos Registrados
        lbl_list = tk.Label(left_frame, text="Equipos Inscritos:", font=("Arial", 10, "bold"), bg="#f4f6f9",
                            fg="#34495e")
        lbl_list.pack(anchor="w", padx=15, pady=(10, 2))

        self.team_listbox = tk.Listbox(left_frame, font=("Arial", 10), bd=1, relief=tk.SOLID, height=10)
        self.team_listbox.pack(fill="both", expand=True, padx=15, pady=5)

        # Botón Generar Fixture
        btn_gen_fixture = tk.Button(left_frame, text="Generar Fixture\n(Todos Vs Todos)", bg="#e5a93c", fg="white",
                                    font=("Arial", 10, "bold"), height=2, command=self.generate_round_robin_fixture)
        btn_gen_fixture.pack(fill="x", padx=15, pady=15)

    def create_middle_panel(self):
        # Panel Central: Fixture de Partidos (Ancho aproximado 330px)
        self.mid_frame = tk.LabelFrame(self.root, text=" Fixture Y Registro De Resultados ", font=("Arial", 11, "bold"),
                                       bg="#f4f6f9", fg="#2c3e50", bd=2, relief=tk.GROOVE)
        self.mid_frame.place(x=225, y=15, width=300, height=580)

        # Tabla/Treeview de Partidos del Fixture
        cols_match = ("ID", "Jor", "Local", "Vis", "Marcador", "Estado")
        self.tree_fixture = ttk.Treeview(self.mid_frame, columns=cols_match, show="headings", height=15)
        self.tree_fixture.pack(fill="both", expand=True, padx=10, pady=10)

        for col in cols_match:
            self.tree_fixture.heading(col, text=col)
            self.tree_fixture.column(col, anchor="center",
                                     width=25 if col in ["ID", "Jor"] else (55 if col in ["Local", "Vis"] else 45))

        # Controles de Marcador
        lbl_controles = tk.Label(self.mid_frame, text="Controles De Marcador:", font=("Arial", 9, "bold"), bg="#f4f6f9",
                                 fg="#34495e")
        lbl_controles.pack(anchor="w", padx=10, pady=2)

        frame_inputs = tk.Frame(self.mid_frame, bg="#f4f6f9")
        frame_inputs.pack(fill="x", padx=10, pady=2)

        lbl_gl = tk.Label(frame_inputs, text="Goles Local:", font=("Arial", 9, "bold"), bg="#f4f6f9")
        lbl_gl.pack(side=tk.LEFT, padx=2)
        self.entry_gl = tk.Entry(frame_inputs, font=("Arial", 10), width=5, justify="center", bd=1, relief=tk.SOLID)
        self.entry_gl.pack(side=tk.LEFT, padx=5)

        lbl_gv = tk.Label(frame_inputs, text="Goles Visitante:", font=("Arial", 9, "bold"), bg="#f4f6f9")
        lbl_gv.pack(side=tk.LEFT, padx=2)
        self.entry_gv = tk.Entry(frame_inputs, font=("Arial", 10), width=5, justify="center", bd=1, relief=tk.SOLID)
        self.entry_gv.pack(side=tk.LEFT, padx=5)

        # Botón Guardar Resultado
        btn_save = tk.Button(self.mid_frame, text="Guardar Resultado", bg="#17a2b8", fg="white",
                             font=("Arial", 9, "bold"), command=self.save_match_result)
        btn_save.pack(fill="x", padx=10, pady=4)

        # Botón Simular Partido
        btn_simulate = tk.Button(self.mid_frame, text="Simular Partido", bg="#6f42c1", fg="white",
                                 font=("Arial", 9, "bold"), command=self.simulate_selected_match)
        btn_simulate.pack(fill="x", padx=10, pady=4)

    def create_right_panel(self):
        # Panel Derecho: Pestañas de Rendimiento y Estadísticas (Ancho aproximado 330px)
        self.right_frame = tk.LabelFrame(self.root, text=" Posiciones Y Resumen Estadístico ",
                                         font=("Arial", 11, "bold"), bg="#f4f6f9", fg="#2c3e50", bd=2, relief=tk.GROOVE)
        self.right_frame.place(x=535, y=15, width=475, height=580)

        # Crear Control de Pestañas (Notebook)
        self.notebook = ttk.Notebook(self.right_frame)
        self.notebook.pack(fill="both", expand=True, padx=5, pady=5)

        # Pestaña 1: Posiciones y Rendimiento
        self.tab_positions = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_positions, text="Tabla De Posiciones")

        columns_pos = ("Pos", "Equipo", "PJ", "PG", "PE", "PP", "GF", "GC", "DG", "PTS", "Prom.GF", "Ef%")
        self.tree_posiciones = ttk.Treeview(self.tab_positions, columns=columns_pos, show="headings")
        self.tree_posiciones.pack(fill="both", expand=True, padx=5, pady=5)

        anchos_pos = {"Pos": 34, "Equipo": 76, "PJ": 26, "PG": 26, "PE": 26, "PP": 26,
                      "GF": 28, "GC": 28, "DG": 30, "PTS": 34, "Prom.GF": 62, "Ef%": 44}
        for col in columns_pos:
            self.tree_posiciones.heading(col, text=col)
            self.tree_posiciones.column(col, anchor="center", width=anchos_pos[col])

        # Pestaña 2: Estadísticas del Torneo
        self.tab_stats = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_stats, text="Estadísticas Del Torneo")

        self.txt_global_stats = tk.Text(self.tab_stats, font=("Arial", 10), bg="#ffffff", bd=1, relief=tk.SOLID,
                                        state=tk.DISABLED)
        self.txt_global_stats.pack(fill="both", expand=True, padx=10, pady=10)

    def create_status_bar(self):
        self.status_frame = tk.Frame(self.root, bd=1, relief=tk.SUNKEN, bg="#e0e0e0")
        self.status_frame.place(x=0, y=615, width=1020, height=35)

        self.lbl_status = tk.Label(self.status_frame,
                                   text="Equipos: 0  |  Partidos Jugados: 0 / 0  |  Último Marcador: Ninguno",
                                   font=("Arial", 9, "bold"), bg="#e0e0e0", fg="#2c3e50")
        self.lbl_status.pack(side=tk.LEFT, padx=15, pady=5)

    def update_status_bar(self):
        total_equipos = len(self.teams)
        total_partidos = len(self.matches)
        partidos_jugados = len(self.results)
        self.lbl_status.config(
            text=f"Equipos: {total_equipos}  |  Partidos Jugados: {partidos_jugados} / {total_partidos}  |  Último Marcador: {self.last_registered_action}")

    def add_team(self):
        name = self.entry_team.get().strip()
        if name == "":
            messagebox.showwarning("Advertencia", "El Nombre Del Equipo No Puede Estar Vacío.")
            return
        if name.lower() in [t.lower() for t in self.teams]:
            messagebox.showwarning("Advertencia", "Este Equipo Ya Está Registrado.")
            return

        self.teams.append(name)
        self.team_listbox.insert(tk.END, name)
        self.entry_team.delete(0, tk.END)
        self.update_leaderboard_tables()

    def remove_team(self):
        selected = self.team_listbox.curselection()
        if not selected:
            messagebox.showwarning("Advertencia", "Seleccione Un Equipo De La Lista De Inscritos Para Eliminar.")
            return

        idx = selected[0]
        team_name = self.teams[idx]
        self.teams.pop(idx)
        self.team_listbox.delete(idx)
        mensaje = f"Se Eliminó El Equipo '{team_name}'."
        # Si ya había un fixture, se borra porque incluía al equipo eliminado
        if self.matches:
            self.matches = []
            self.results = {}
            self.last_registered_action = "Ninguno"
            self.refresh_fixture_view()
            mensaje += " Como Ya Había Un Fixture, Se Borró. Genéralo De Nuevo."
        messagebox.showinfo("Éxito", mensaje)
        self.update_leaderboard_tables()

    def generate_round_robin_fixture(self):
        if len(self.teams) < 2:
            messagebox.showwarning("Advertencia", "Se Necesitan Al Menos 2 Equipos Para Generar El Fixture.")
            return

        if self.matches:
            confirm = messagebox.askyesno("Confirmar Regeneración",
                                          "Ya Existe Un Fixture Activo. ¿Desea Regenerarlo? Se Borrarán Todos Los Marcadores Guardados.")
            if not confirm:
                return

        self.matches = []
        self.results = {}
        self.last_registered_action = "Ninguno"

        n = len(self.teams)
        temp_teams = list(self.teams)
        if n % 2 != 0:
            temp_teams.append("BYE")
            n += 1

        for round_idx in range(n - 1):
            for i in range(n // 2):
                home = temp_teams[i]
                away = temp_teams[n - 1 - i]
                if home != "BYE" and away != "BYE":
                    self.matches.append((home, away, round_idx + 1))
            temp_teams = [temp_teams[0]] + [temp_teams[-1]] + temp_teams[1:-1]

        self.refresh_fixture_view()
        messagebox.showinfo("Éxito", f"Fixture De Ida Generado Con {len(self.matches)} Partidos.")
        self.update_leaderboard_tables()

    def refresh_fixture_view(self):
        for row in self.tree_fixture.get_children():
            self.tree_fixture.delete(row)

        for idx, (loc, vis, jor) in enumerate(self.matches):
            if idx in self.results:
                gl, gv = self.results[idx]
                marcador = f"{gl} - {gv}"
                estado = "Finalizado"
            else:
                marcador = "Pendiente"
                estado = "No Jugado"
            self.tree_fixture.insert("", tk.END, values=(idx + 1, jor, loc, vis, marcador, estado))

    def save_match_result(self):
        selected = self.tree_fixture.selection()
        if not selected:
            messagebox.showwarning("Advertencia", "Selecciona Un Partido Del Fixture Para Registrar.")
            return

        item = selected[0]
        values = self.tree_fixture.item(item, "values")
        idx = int(values[0]) - 1

        try:
            gl = int(self.entry_gl.get())
            gv = int(self.entry_gv.get())
            if gl < 0 or gv < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Por Favor Ingrese Una Cantidad Válida De Goles.")
            return

        self.results[idx] = (gl, gv)
        loc, vis, _ = self.matches[idx]
        self.last_registered_action = f"{loc} {gl} - {gv} {vis}"
        self.refresh_fixture_view()
        self.entry_gl.delete(0, tk.END)
        self.entry_gv.delete(0, tk.END)
        self.update_leaderboard_tables()

    def simulate_selected_match(self):
        selected = self.tree_fixture.selection()
        if not selected:
            messagebox.showwarning("Advertencia", "Selecciona Un Partido Del Fixture Para Simular.")
            return

        item = selected[0]
        values = self.tree_fixture.item(item, "values")
        idx = int(values[0]) - 1

        # Simulación de marcador realista (pesos de goles)
        posibles_goles = [0, 1, 2, 3, 4, 5]
        pesos_goles = [0.25, 0.35, 0.22, 0.12, 0.04, 0.02]

        gl = random.choices(posibles_goles, pesos_goles)[0]
        gv = random.choices(posibles_goles, pesos_goles)[0]

        self.results[idx] = (gl, gv)
        loc, vis, _ = self.matches[idx]
        self.last_registered_action = f"{loc} {gl} - {gv} {vis} (Simulado)"
        self.refresh_fixture_view()
        self.update_leaderboard_tables()

    def load_demo_data(self):
        self.teams = ["Barcelona", "Real Madrid", "Bayern Munich", "Manchester City", "Juventus", "PSG"]
        self.team_listbox.delete(0, tk.END)
        for team in self.teams:
            self.team_listbox.insert(tk.END, team)

        self.matches = []
        self.results = {}
        self.last_registered_action = "Ninguno"

        n = len(self.teams)
        temp_teams = list(self.teams)
        for round_idx in range(n - 1):
            for i in range(n // 2):
                home = temp_teams[i]
                away = temp_teams[n - 1 - i]
                self.matches.append((home, away, round_idx + 1))
            temp_teams = [temp_teams[0]] + [temp_teams[-1]] + temp_teams[1:-1]

        demo_scores = [
            (2, 1), (3, 3), (1, 0), (0, 2), (2, 4),
            (1, 1), (4, 1), (2, 0), (0, 3), (1, 2),
            (3, 1), (1, 0), (2, 2), (0, 1), (3, 2)
        ]

        for i, score in enumerate(demo_scores):
            if i < len(self.matches):
                self.results[i] = score

        self.refresh_fixture_view()
        messagebox.showinfo("Éxito", "Demostración De 6 Equipos Y Resultados Precargados Exitosamente.")
        self.update_leaderboard_tables()

    def update_leaderboard_tables(self):
        stats = {t: {"PJ": 0, "PG": 0, "PE": 0, "PP": 0, "GF": 0, "GC": 0, "DG": 0, "PTS": 0, "EF": 0.0} for t in
                 self.teams}

        total_goals = 0
        goals_per_match = []

        for idx, (gl, gv) in self.results.items():
            loc, vis, _ = self.matches[idx]

            stats[loc]["PJ"] += 1
            stats[vis]["PJ"] += 1
            stats[loc]["GF"] += gl
            stats[loc]["GC"] += gv
            stats[vis]["GF"] += gv
            stats[vis]["GC"] += gl

            total_goals += (gl + gv)
            goals_per_match.append(gl + gv)

            if gl > gv:
                stats[loc]["PG"] += 1
                stats[vis]["PP"] += 1
                stats[loc]["PTS"] += 3
            elif gv > gl:
                stats[vis]["PG"] += 1
                stats[loc]["PP"] += 1
                stats[vis]["PTS"] += 3
            else:
                stats[loc]["PE"] += 1
                stats[vis]["PE"] += 1
                stats[loc]["PTS"] += 1
                stats[vis]["PTS"] += 1

        for team in stats:
            stats[team]["DG"] = stats[team]["GF"] - stats[team]["GC"]
            pj = stats[team]["PJ"]
            pts = stats[team]["PTS"]
            stats[team]["EF"] = (pts / (3 * pj)) * 100 if pj > 0 else 0.0

        sorted_teams = sorted(
            stats.keys(),
            key=lambda x: (-stats[x]["PTS"], -stats[x]["DG"], -stats[x]["GF"], x.lower())
        )

        for row in self.tree_posiciones.get_children():
            self.tree_posiciones.delete(row)

        for pos, team in enumerate(sorted_teams, 1):
            s = stats[team]
            prom_gf = s["GF"] / s["PJ"] if s["PJ"] > 0 else 0.0
            self.tree_posiciones.insert("", tk.END, values=(
                pos, team, s["PJ"], s["PG"], s["PE"], s["PP"],
                s["GF"], s["GC"], s["DG"], s["PTS"], f"{prom_gf:.2f}", f"{s['EF']:.1f}%"
            ))

        total_matches = len(self.matches)
        played_matches = len(self.results)
        pending_matches = total_matches - played_matches
        avg_goals = total_goals / played_matches if played_matches > 0 else 0.0

        std_dev_str = "N/A"
        if played_matches >= 2:
            variance = sum((x - avg_goals) ** 2 for x in goals_per_match) / (played_matches - 1)
            std_dev_str = f"{math.sqrt(variance):.2f}"

        most_goals_team = "Ninguno"
        max_gf = -1
        for team, values in stats.items():
            if values["GF"] > max_gf:
                max_gf = values["GF"]
                most_goals_team = team
            elif values["GF"] == max_gf and max_gf > -1:
                most_goals_team += f", {team}"

        best_defense_team = "Ninguno"
        min_avg_gc = float("inf")
        for team, values in stats.items():
            if values["PJ"] >= 1:
                avg_gc = values["GC"] / values["PJ"]
                if avg_gc < min_avg_gc:
                    min_avg_gc = avg_gc
                    best_defense_team = team
                elif avg_gc == min_avg_gc:
                    best_defense_team += f", {team}"

        if min_avg_gc == float("inf"):
            min_avg_gc_str = "N/A"
        else:
            min_avg_gc_str = f"{min_avg_gc:.2f} Goles/Partido"

        self.txt_global_stats.config(state=tk.NORMAL)
        self.txt_global_stats.delete("1.0", tk.END)

        stats_summary = (
            f"Partidos Disputados: {played_matches}\n"
            f"Partidos Pendientes: {pending_matches}\n"
            f"Total De Goles: {total_goals}\n"
            f"Promedio De Goles Por Partido: {avg_goals:.2f}\n"
            f"Desviación Estándar De Goles: {std_dev_str}\n\n"
            f"★ Equipo Más Goleador: {most_goals_team} ({max_gf if max_gf >= 0 else 0} Goles)\n"
            f"★ Valla Menos Vencida: {best_defense_team} ({min_avg_gc_str})\n"
        )

        self.txt_global_stats.insert(tk.END, stats_summary)
        self.txt_global_stats.config(state=tk.DISABLED)
        self.update_status_bar()


# Lanzar la aplicación
FixtureApp()