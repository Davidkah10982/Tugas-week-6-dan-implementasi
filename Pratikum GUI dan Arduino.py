import tkinter as tk
from tkinter import messagebox

class MonitorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Monitor RPM, Servo & Sensor")
        self.root.geometry("700x400")

        self._setup_ui()

    def _setup_ui(self):
        # Judul
        title = tk.Label(self.root, text="SISTEM MONITOR & TRACKER",
                         font=("Arial", 16, "bold"))
        title.pack(pady=10)

        main_frame = tk.Frame(self.root)
        main_frame.pack()

        # LEFT SIDE
        left_frame = tk.Frame(main_frame)
        left_frame.grid(row=0, column=0, padx=20)

        self._create_widgets(left_frame, "RPM Motor Kanan")
        self._create_widgets(left_frame, "RPM Motor Kiri")
        self._create_widgets(left_frame, "Derajat Servo")

        # Simulasi Canvas
        sim_label = tk.Label(left_frame, text="Simulasi Gerakan Robot",
                             font=("Arial", 10, "bold"))
        sim_label.pack(pady=5)

        self.canvas = tk.Canvas(left_frame, width=200, height=150, bg="white")
        self.canvas.pack()

        # Titik robot
        self.robot = self.canvas.create_oval(90, 65, 110, 85, fill="blue")

        # Separator
        separator = tk.Frame(main_frame, width=2, height=300, bg="black")
        separator.grid(row=0, column=1, padx=10)

        # RIGHT SIDE
        right_frame = tk.Frame(main_frame)
        right_frame.grid(row=0, column=2, padx=20)

        status_label = tk.Label(right_frame, text="Status Sensor",
                                font=("Arial", 12, "bold"))
        status_label.pack(pady=10)

        self.sensors = []
        for i in range(5):
            frame = tk.Frame(right_frame)
            frame.pack(anchor="w", pady=3)

            led = tk.Canvas(frame, width=15, height=15)
            led.create_oval(2, 2, 13, 13, fill="gray")
            led.pack(side=tk.LEFT, padx=5)

            label = tk.Label(frame, text=f"Sensor {i+1}", width=10, anchor="w")
            label.pack(side=tk.LEFT)

            bar = tk.Canvas(frame, width=100, height=10, bg="lightgray")
            bar.pack(side=tk.LEFT, padx=5)

            self.sensors.append((led, bar))

        update_btn = tk.Button(right_frame, text="Update Sensor",
                               command=self.update_sensor)
        update_btn.pack(pady=10)

    def _create_widgets(self, parent, label_text):
        frame = tk.Frame(parent)
        frame.pack(anchor="w", pady=3)

        label = tk.Label(frame, text=label_text, width=18, anchor="w")
        label.pack(side=tk.LEFT)

        entry = tk.Entry(frame, width=10)
        entry.pack(side=tk.LEFT, padx=5)

        btn = tk.Button(frame, text="OK",
                        command=lambda: self._validate_input(entry))
        btn.pack(side=tk.LEFT)

    def _validate_input(self, entry):
        try:
            val = int(entry.get())
            messagebox.showinfo("Info", f"Input diterima: {val}")
            self.move_robot(val)
        except:
            messagebox.showerror("Error", "Harus angka!")

    def move_robot(self, val):
        # Gerakan sederhana (geser kanan kiri)
        self.canvas.move(self.robot, val/10, 0)

    def update_sensor(self):
        import random
        for led, bar in self.sensors:
            color = "green" if random.choice([True, False]) else "gray"
            led.itemconfig(1, fill=color)

            width = random.randint(10, 100)
            bar.delete("all")
            bar.create_rectangle(0, 0, width, 10, fill="green")

# Run
if __name__ == "__main__":
    root = tk.Tk()
    app = MonitorApp(root)
    root.mainloop()