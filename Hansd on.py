import tkinter as tk
from tkinter import ttk

root = tk.Tk()

root.title("Demo Widget Tkinter")
root.geometry("300x400")
# Header
tk.Label(root, text="Widget", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=5)
tk.Label(root, text="Contoh", font=("Arial", 12, "bold")).grid(row=0, column=1, padx=10, pady=5)



# 1. Button
label_btn = tk.Label(root, text="Button")
label_btn.grid(row=1, column=0, sticky="w", padx=10)
btn = tk.Button(root, text="Click Me!")
btn.grid(row=1, column=0, padx=10, pady=5)

# 2. Checkbutton
label_chk = tk.Label(root, text="Checkbutton")
label_chk.grid(row=2, column=0, sticky="w", padx=10)
chk = tk.Checkbutton(root, text="Check Me!")
chk.grid(row=2, column=0, padx=10, pady=5)

# 3. Entry
label_entry = tk.Label(root, text="Entry")
label_entry.grid(row=3, column=0, sticky="w", padx=10)
entry = tk.Entry(root)
entry.grid(row=3, column=0, padx=10, pady=5)

# 4. Text
label_txt = tk.Label(root, text="Text")
txt = tk.Text(root, height=5, width=30)
txt.grid(row=4, column=0, padx=10, pady=5)

# 5. Canvas
label_canvas = tk.Label(root, text="Canvas")
label_canvas.grid(row=5, column=0, sticky="w", padx=10)
canvas = tk.Canvas(root, width=200, height=100, bg="lightgray")
canvas.grid(row=5, column=0, padx=10, pady=5)

# 6. Radiobutton
label_rad = tk.Label(root, text="Radiobutton")
label_rad.grid(row=6, column=0, sticky="w", padx=10)
rad = tk.Radiobutton(root, text="Opsi 1")
rad.grid(row=6, column=0, padx=10, pady=5)

# 7. Listbox
label_lst = tk.Label(root, text="Listbox")
label_lst.grid(row=7, column=0, sticky="w", padx=10)
lst = tk.Listbox(root)
lst.grid(row=7, column=0, padx=10, pady=5)

# 8. Combobox
label_combo = tk.Label(root, text="Combobox")
label_combo.grid(row=8, column=0, sticky="w", padx=10)
combo = ttk.Combobox(root)
combo['values'] = ("Opsi 1", "Opsi 2", "Opsi 3")
combo.grid(row=8, column=0, padx=10, pady=5)

# 9. Scale
label_scale = tk.Label(root, text="Scale")
scale = tk.Scale(root, from_=0, to=100, orient="horizontal")
scale.grid(row=9, column=0, padx=10, pady=5)

# 10. Scrollbar + Text (sebagai demo)
tk
txt_frame = tk.Frame(root)
txt_frame.grid(row=10, column=0, padx=10, pady=5)
txt = tk.Text(txt_frame, height=5, width=30)
txt.pack(side="left", fill="both", expand=True)
scrollbar = tk.Scrollbar(txt_frame, orient="vertical", command=txt.yview)
scrollbar.pack(side="right", fill="y")
txt.config(yscrollcommand=scrollbar.set)


scrollbar.config(command=txt.yview)
root.mainloop()