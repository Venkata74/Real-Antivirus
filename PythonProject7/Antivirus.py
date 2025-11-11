import os
import hashlib
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# --- Antivirus Core Logic ---
def hash_file(filepath):
    """Return SHA256 hash of a file"""
    sha256 = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception:
        return None

def load_signatures():
    """Load virus signatures from a text file"""
    if not os.path.exists("virus_definitions.txt"):
        with open("virus_definitions.txt", "w") as f:
            f.write("0000000000000000000000000000000000000000000000000000000000000000\n")  # dummy hash
    with open("virus_definitions.txt", "r") as file:
        return [line.strip() for line in file.readlines()]

def scan_directory(folder_path):
    """Scan the selected folder for infected files"""
    virus_found = False
    signatures = load_signatures()
    infected_files = []

    files_to_scan = []
    for root, _, files in os.walk(folder_path):
        for filename in files:
            files_to_scan.append(os.path.join(root, filename))

    total_files = len(files_to_scan)
    if total_files == 0:
        result_text.insert(tk.END, "No files found in selected directory.\n")
        return

    for count, file_path in enumerate(files_to_scan, start=1):
        result_text.insert(tk.END, f"Scanning: {file_path}\n")
        result_text.see(tk.END)
        window.update_idletasks()

        file_hash = hash_file(file_path)
        if file_hash in signatures:
            result_text.insert(tk.END, f"[INFECTED] {file_path}\n")
            infected_files.append(file_path)
            virus_found = True
        else:
            result_text.insert(tk.END, f"[SAFE] {file_path}\n")

        progress['value'] = (count / total_files) * 100
        window.update_idletasks()

    if virus_found:
        messagebox.showwarning("Scan Complete", "Threats detected! Check log for details.")
    else:
        result_text.insert(tk.END, "\n✅ No infected files found.\n")
        messagebox.showinfo("Scan Complete", "Your system is clean.")

# --- GUI Section ---
def select_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, f"Scanning Folder: {folder_selected}\n")
        progress['value'] = 0
        window.update_idletasks()
        scan_directory(folder_selected)

# --- GUI Window ---
window = tk.Tk()
window.title(" Real Antivirus")
window.geometry("600x400")
window.resizable(False, False)

# Title Label
title_label = tk.Label(window, text="🛡  Real Antivirus", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Select Folder Button
scan_button = tk.Button(window, text="Scan File", font=("Arial", 12, "bold"),
                        bg="#0078D7", fg="white", command=select_folder)
scan_button.pack(pady=10)

# Progress Bar
progress = ttk.Progressbar(window, orient="horizontal", length=400, mode="determinate")
progress.pack(pady=10)

# Results Text Box
result_text = tk.Text(window, height=10, width=70, wrap="word", font=("Consolas", 10))
result_text.pack(pady=10)

# Exit Button
exit_button = tk.Button(window, text="Exit", font=("Arial", 10, "bold"), bg="black", fg="red",
                        width=10, command=window.destroy)
exit_button.pack(pady=5)

# Run the App
window.mainloop()