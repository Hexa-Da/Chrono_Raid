import tkinter as tk
from tkinter import messagebox, filedialog
import time
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment
from config import Config

config = Config.get_config()
path_xlsx_gc = config["path_xlsx_gc"]

class ChronometreApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chronomètre grande course")
        self.root.geometry(config["geometry"])
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.running = False
        self.start_time = 0
        self.elapsed_time = 0
        self.type = "Grande course"
        self.dossards = []  # Liste des dossards importés
        self.stage_times = {}  # dossard: {'vtt': None, 'trail': None, 'total': None, 'trail_start': None}

        button_font = config["button_font"]
        text_font = config["text_font"]
        button_width = config["button_width"]
        button_height = config["button_height"]

        self.type_label = tk.Label(root, text=f"{self.type}", font=text_font, width=30, height=2, fg="red")
        self.type_label.pack(pady=10)

        self.import_button = tk.Button(root, text="Importer dossards", font=button_font, width=button_width, height=button_height, bg="white", fg="black", command=self.import_dossards)
        self.import_button.pack(pady=10)

        self.timer_label = tk.Label(root, text="00:00:00", font=("Helvetica", 24))
        self.timer_label.pack(pady=20)

        self.dossard_entry_label = tk.Label(root, text="Numéro de dossard :", font=("Helvetica", 20))
        self.dossard_entry_label.pack(pady=1)
        self.dossard_entry = tk.Entry(root, font=("Helvetica", 20))
        self.dossard_entry.pack(pady=5)

        self.start_button = tk.Button(root, text="Lancer la course", font=button_font, width=button_width, height=button_height, bg="black", fg="green", command=self.start)
        self.start_button.pack(pady=30)

        self.vtt_button = tk.Button(root, text="Temps VTT", font=button_font, width=button_width, height=button_height, bg="white", fg="green", command=self.save_vtt)
        self.vtt_button.pack(pady=5)

        self.trail_button = tk.Button(root, text="Temps Trail", font=button_font, width=button_width, height=button_height, bg="white", fg="green", command=self.save_trail)
        self.trail_button.pack(pady=5)

        self.end_button = tk.Button(root, text="Fin de la course", font=button_font, width=button_width, height=button_height,  bg="white", fg="green", command=self.end_race)
        self.end_button.pack(pady=30)

        self.update_timer()

    def import_dossards(self):
        file_path = filedialog.askopenfilename(title="Sélectionner le fichier de dossards", filetypes=[("Excel files", "*.xlsx")])
        if not file_path:
            return
        try:
            wb = load_workbook(file_path)
            ws = wb.active
            self.dossards = []
            self.stage_times = {}
            # Chercher la colonne 'dossard' (insensible à la casse, espaces ignorés)
            header = [str(cell.value).strip().lower().replace(' ', '') for cell in next(ws.iter_rows(min_row=1, max_row=1))]
            dossard_col_idx = None
            for idx, col_name in enumerate(header):
                if col_name in ["dossard", "dossards", "numdossard", "n°dossard", "numero", "numéro"]:
                    dossard_col_idx = idx
                    break
            if dossard_col_idx is None:
                messagebox.showerror("Erreur d'import", "Aucune colonne 'dossard' trouvée dans le fichier.")
                return
            for row in ws.iter_rows(min_row=2, values_only=True):
                dossard = str(row[dossard_col_idx]).strip() if row[dossard_col_idx] is not None else ''
                if dossard:
                    self.dossards.append(dossard)
                    self.stage_times[dossard] = {'vtt': None, 'trail': None, 'total': None, 'trail_start': None}
            messagebox.showinfo("Import réussi", f"{len(self.dossards)} dossards importés.")
        except Exception as e:
            messagebox.showerror("Erreur d'import", str(e))

    def start(self):
        if not self.running:
            self.running = True
            self.start_time = time.time() - self.elapsed_time
            self.update_timer()

    def update_timer(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            minutes = int(self.elapsed_time // 60)
            seconds = int(self.elapsed_time % 60)
            milliseconds = int((self.elapsed_time * 100) % 100)
            self.timer_label.config(text=f"{minutes:02}:{seconds:02}:{milliseconds:02}")
        self.root.after(50, self.update_timer)

    def save_vtt(self):
        dossard = self.dossard_entry.get().strip()
        if dossard in self.stage_times:
            vtt_time = round(self.elapsed_time, 2)
            if self.stage_times[dossard]['total'] is None:
                if self.stage_times[dossard]['vtt'] is not None:
                    if messagebox.askyesno("Confirmation", f"Temps VTT déjà enregistré pour dossard {dossard}.\nVoulez-vous le modifier ?"):
                        self.stage_times[dossard]['vtt'] = vtt_time
                        # Début du trail pour ce dossard
                        self.stage_times[dossard]['trail_start'] = self.elapsed_time
                else:
                    messagebox.showinfo("Confirmation", f"Temps VTT enregistré pour dossard {dossard} à {vtt_time} secondes. Début du trail !")
                    self.stage_times[dossard]['vtt'] = vtt_time
                    self.stage_times[dossard]['trail_start'] = self.elapsed_time
            else:
                messagebox.showerror("Erreur", f"Ce dossard à déjà été enregistré.")
        else:
            messagebox.showerror("Erreur", f"Dossard {dossard} non trouvé.")

    def save_trail(self):
        dossard = self.dossard_entry.get().strip()
        if dossard in self.stage_times:
            trail_start = self.stage_times[dossard]['trail_start']
            vtt_time = self.stage_times[dossard]['vtt']
            if trail_start is not None and vtt_time is not None:
                trail_time = round(self.elapsed_time - trail_start, 2)
                total_time = round(vtt_time + trail_time, 2)
                if self.stage_times[dossard]['trail'] is not None:
                    if messagebox.askyesno("Confirmation", f"Temps Trail déjà enregistré pour dossard {dossard}.\nVoulez-vous le modifier ?"):
                        self.stage_times[dossard]['trail'] = trail_time
                        self.stage_times[dossard]['total'] = total_time
                        messagebox.showinfo("Confirmation", f"Temps Trail enregistré pour dossard {dossard} à {trail_time} secondes.\nTemps total : {total_time} secondes.")
                else:
                    messagebox.showerror("Confirmation", f"Temps Trail enregistré pour dossard {dossard} à {trail_time} secondes.\nTemps total : {total_time} secondes.")
                    self.stage_times[dossard]['trail'] = trail_time
                    self.stage_times[dossard]['total'] = total_time
            else:
                messagebox.showerror("Erreur", f"Il faut d'abord enregistrer le temps VTT pour ce dossard.")
        else:
            messagebox.showerror("Erreur", f"Dossard {dossard} non trouvé.")

    def end_race(self):
        if not self.dossards:
            messagebox.showerror("Erreur", "Aucun dossard n'a été importé.")
            return
        if messagebox.askyesno("Confirmation", "Voulez-vous vraiment terminer la course ?"):
            self.running = False
            messagebox.showinfo("Confirmation", "La course est terminée. Les résultats vont s'afficher.")
            self.show_results_window()

    def show_results_window(self):
        results_window = tk.Toplevel(self.root)
        results_window.title("Résultats de la grande course")
        results_window.geometry("800x600")
        results_window.configure(bg="white")
        # Fermer l'application quand la fenêtre des résultats est fermée
        results_window.protocol("WM_DELETE_WINDOW", self.root.destroy)

        title_label = tk.Label(results_window, text="Classement grande course", font=("Helvetica", 16, "bold"), bg="white", fg="black")
        title_label.pack(pady=10)

        frame = tk.Frame(results_window, bg="lightgray", bd=2, relief="solid")
        frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        # Préparer les résultats triés par temps total (si dispo)
        classement = []
        for dossard in self.dossards:
            vtt = self.stage_times[dossard]['vtt']
            trail = self.stage_times[dossard]['trail']
            total = self.stage_times[dossard]['total']
            classement.append((dossard, vtt, trail, total))
        # Trier par temps total si dispo, sinon par None à la fin
        classement.sort(key=lambda x: (x[3] is None, x[3] if x[3] is not None else float('inf')))

        header = f"{'Position':<10} {'Dossard':<10} {'VTT':<15} {'Trail':<15} {'Total':<15}\n"
        results_text = header
        results_text += "-" * 75 + "\n"

        def fmt(t):
            if t is None:
                return "-"
            h, rem = divmod(t, 3600)
            m, s = divmod(rem, 60)
            return f"{int(h):02}:{int(m):02}:{s:05.2f}"

        for idx, (dossard, vtt, trail, total) in enumerate(classement):
            results_text += f"{(idx+1) if total is not None else '-':<10} {dossard:<10} {fmt(vtt):<15} {fmt(trail):<15} {fmt(total):<15}\n"

        results_text_widget = tk.Text(frame, font=("Courier", 12), bg="white", fg="black")
        results_text_widget.insert(tk.END, results_text)
        results_text_widget.config(state=tk.DISABLED)
        results_text_widget.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.export_to_xlsx(classement)
        # Fermer la fenêtre principale du chrono
        self.root.withdraw()

    def export_to_xlsx(self, classement, filename=path_xlsx_gc):
        messagebox.showinfo("Confirmation", "Les résultats ont été exportés.")
        wb = Workbook()
        ws = wb.active
        ws.title = "Résultats"
        ws.append(["Position", "Dossard", "VTT", "Trail", "Total"])
        def fmt(t):
            if t is None:
                return "-"
            h, rem = divmod(t, 3600)
            m, s = divmod(rem, 60)
            return f"{int(h):02}:{int(m):02}:{s:05.2f}"
        for idx, (dossard, vtt, trail, total) in enumerate(classement):
            pos = idx+1 if total is not None else "-"
            ws.append([pos, dossard, fmt(vtt), fmt(trail), fmt(total)])
        for col in ws.columns:
            for cell in col:
                cell.alignment = Alignment(horizontal='left')
        for col_letter in ['A', 'B', 'C', 'D', 'E']:
            ws.column_dimensions[col_letter].width = 20
        wb.save(filename)

    def on_closing(self):
        if messagebox.askyesno("Quitter", "Voulez-vous vraiment quitter l'application ?"):
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ChronometreApp(root)
    root.mainloop()

