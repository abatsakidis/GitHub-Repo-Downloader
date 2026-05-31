import customtkinter as ctk
import requests
import os
import ctypes  # ΠΡΟΣΘΕΣΕ ΑΥΤΟ ΕΔΩ
from tkinter import filedialog, messagebox

# --- ΔΙΟΡΘΩΣΗ: Πρέπει να γίνει το import πριν το try/except ---

# Δίνουμε ένα μοναδικό ID στην εφαρμογή για να ξεχωρίσει στην Taskbar
myappid = 'mycompany.githubdownloader.v1' 
try:
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
except Exception:
    pass


# Ρύθμιση εμφάνισης
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class GitHubDownloader(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("GitHub Repo Downloader")
        
        try:
            # Βρίσκει τη διαδρομή του τρέχοντος αρχείου
            base_path = os.path.dirname(os.path.abspath(__file__))
            icon_path = os.path.join(base_path, "icon.ico")
            self.iconbitmap(icon_path)
        except:
            pass
            
        # Κεντράρισμα παραθύρου
        width, height = 500, 600
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        # UI Στοιχεία
        self.label = ctk.CTkLabel(self, text="GitHub Username:", font=("Arial", 14))
        self.label.pack(pady=10)

        self.entry = ctk.CTkEntry(self, width=300)
        self.entry.pack(pady=5)

        self.btn_fetch = ctk.CTkButton(self, text="Αναζήτηση Repos", command=self.fetch_repos)
        self.btn_fetch.pack(pady=10)

        self.btn_select_all = ctk.CTkButton(self, text="Επιλογή Όλων", command=self.select_all, width=150, fg_color="gray")
        self.btn_select_all.pack(pady=5)

        # Label για τον μετρητή
        self.lbl_count = ctk.CTkLabel(self, text="Επιλεγμένα: 0", font=("Arial", 12, "bold"))
        self.lbl_count.pack(pady=5)

        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=400, height=250)
        self.scrollable_frame.pack(pady=10, padx=20)

        self.btn_download = ctk.CTkButton(self, text="Λήψη Επιλεγμένων", command=self.download_repos, fg_color="green", height=40)
        self.btn_download.pack(pady=15)

        self.checkboxes = []

    def center_messagebox(self):
        # Βοηθητική μέθοδος για να "αναγκάζουμε" τα παράθυρα μηνυμάτων να είναι στο κέντρο
        self.eval('tk::PlaceWindow ._default_dialog center')

    def update_count(self):
        count = sum(1 for cb in self.checkboxes if cb.get())
        self.lbl_count.configure(text=f"Επιλεγμένα: {count}")

    def fetch_repos(self):
        user = self.entry.get()
        if not user: return
        
        try:
            response = requests.get(f"https://api.github.com/users/{user}/repos?per_page=100")
            repos = response.json()
            
            for widget in self.scrollable_frame.winfo_children():
                widget.destroy()
            self.checkboxes = []

            for repo in repos:
                # Χρησιμοποιούμε command για να ανανεώνεται ο μετρητής κάθε φορά που αλλάζει το checkbox
                cb = ctk.CTkCheckBox(self.scrollable_frame, text=repo['name'], command=self.update_count)
                cb.pack(anchor="w", pady=2)
                self.checkboxes.append(cb)
            self.update_count()
        except:
            self.center_messagebox()
            messagebox.showerror("Σφάλμα", "Δεν βρέθηκε ο χρήστης ή σφάλμα σύνδεσης.")

    def select_all(self):
        for cb in self.checkboxes:
            cb.select()
        self.update_count()

    def download_repos(self):
        target_dir = filedialog.askdirectory(title="Επιλέξτε φάκελο αποθήκευσης")
        if not target_dir: return

        count = 0
        username = self.entry.get()
        
        for cb in self.checkboxes:
            if cb.get():
                repo_name = cb.cget("text")
                for branch in ['main', 'master']:
                    url = f"https://github.com/{username}/{repo_name}/archive/refs/heads/{branch}.zip"
                    r = requests.get(url)
                    if r.status_code == 200:
                        with open(os.path.join(target_dir, f"{repo_name}.zip"), 'wb') as f:
                            f.write(r.content)
                        count += 1
                        break
        
        self.center_messagebox()
        messagebox.showinfo("Επιτυχία", f"Ολοκληρώθηκε η λήψη {count} repositories!")

if __name__ == "__main__":
    app = GitHubDownloader()
    app.mainloop()