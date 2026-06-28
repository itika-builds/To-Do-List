import tkinter as tk
from tkinter import font

# --- Setup main window ---
root = tk.Tk()
root.title("🌸 My Cute To-Do List 🌸")
root.geometry("400x500")
root.configure(bg="#fff0f5")  # soft pink background

# --- Fonts ---
title_font = font.Font(family="Helvetica", size=18, weight="bold")
task_font = font.Font(family="Helvetica", size=12)

# --- Title ---
title_label = tk.Label(root, text="✨ To-Do List ✨", font=title_font, bg="#fff0f5", fg="#d6336c")
title_label.pack(pady=15)

# --- Entry + Add button frame ---
entry_frame = tk.Frame(root, bg="#fff0f5")
entry_frame.pack(pady=5)

task_entry = tk.Entry(entry_frame, font=task_font, width=22, bd=2, relief="groove")
task_entry.pack(side=tk.LEFT, padx=5)

def add_task():
    task_text = task_entry.get().strip()
    if task_text != "":
        task_listbox.insert(tk.END, "🔸 " + task_text)
        task_entry.delete(0, tk.END)

add_button = tk.Button(entry_frame, text="➕ Add", command=add_task,
                        bg="#ffb6c1", fg="white", font=task_font, relief="flat")
add_button.pack(side=tk.LEFT)

# --- Task listbox ---
task_listbox = tk.Listbox(root, font=task_font, width=35, height=15,
                           bg="#ffe4ec", selectbackground="#ffb6c1",
                           bd=2, relief="groove")
task_listbox.pack(pady=15)

# --- Buttons frame ---
button_frame = tk.Frame(root, bg="#fff0f5")
button_frame.pack(pady=5)

def complete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)
    except IndexError:
        pass
def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)
    except IndexError:
        pass
 

complete_button = tk.Button(button_frame, text="✅ Mark Done", command=complete_task,
                             bg="#b5e7a0", fg="white", font=task_font, relief="flat")
complete_button.pack(side=tk.LEFT, padx=5)

quit_button = tk.Button(button_frame, text="👋 Quit", command=root.destroy,
                         bg="#ffaaa5", fg="white", font=task_font, relief="flat")
quit_button.pack(side=tk.LEFT, padx=5)
delete_button = tk.Button(button_frame , text = " Delete" , command = delete_task ,
                          bg = "blue" , fg = "white" ,font = task_font , relief = "flat")
delete_button.pack(side=tk.LEFT , padx = 5)
                         

# --- Run the app ---
root.mainloop()