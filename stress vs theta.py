import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class StressThetaApp:
    def __init__(self, root):
        self.root = root
        root.title("Stress vs Theta")
        root.geometry("950x700")

        self.entries = {}
        self.build_ui()
        self.build_plot()
        self.plot()

    def build_ui(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill=tk.X)

        self.add_input(frame, "σx", -200, 200, -80, 0)
        self.add_input(frame, "σy", -200, 200, 50, 1)
        self.add_input(frame, "τxy", -100, 100, -25, 2)

        ttk.Button(frame, text="Plot", command=self.plot)\
            .grid(row=0, column=6, padx=10)

        self.result = ttk.Label(self.root, font=("Arial", 11))
        self.result.pack(pady=5)

    def add_input(self, parent, name, lo, hi, default, col):
        ttk.Label(parent, text=f"{name} (MPa):").grid(row=0, column=col*2)
        e = ttk.Entry(parent, width=7)
        e.insert(0, str(default))
        e.grid(row=0, column=col*2+1)

        s = ttk.Scale(parent, from_=lo, to=hi, orient="horizontal",
                      command=lambda v, ent=e: self.sync_entry(ent, v))
        s.set(default)
        s.grid(row=1, column=col*2, columnspan=2, sticky="ew")

        e.bind("<KeyRelease>", lambda _, sl=s, ent=e: self.sync_slider(sl, ent))
        self.entries[name] = e

    def build_plot(self):
        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def sync_entry(self, entry, val):
        entry.delete(0, tk.END)
        entry.insert(0, f"{float(val):.1f}")
        self.plot()

    def sync_slider(self, slider, entry):
        try:
            slider.set(float(entry.get()))
            self.plot()
        except ValueError:
            pass

    def plot(self):
        try:
            sx = float(self.entries["σx"].get())
            sy = float(self.entries["σy"].get())
            txy = float(self.entries["τxy"].get())
        except ValueError:
            return

        theta = np.linspace(0, np.pi, 1000)
        deg = np.degrees(theta)

        avg = (sx + sy) / 2
        R = np.sqrt(((sx - sy)/2)**2 + txy**2)

        sigma = avg + ((sx - sy)/2)*np.cos(2*theta) + txy*np.sin(2*theta)
        tau = -((sx - sy)/2)*np.sin(2*theta) + txy*np.cos(2*theta)

        self.ax.clear()
        self.ax.plot(deg, sigma, label="σ(θ)")
        self.ax.plot(deg, tau, label="τ(θ)")
        self.ax.axhline(avg + R, ls="--", label="σ1")
        self.ax.axhline(avg - R, ls="--", label="σ2")
        self.ax.axhline(R, ls=":")
        self.ax.axhline(-R, ls=":")

        self.ax.set(xlabel="θ (deg)", ylabel="Stress (MPa)")
        self.ax.grid()
        self.ax.legend()

        lim = 1.2 * max(abs(avg + R), abs(avg - R), abs(R))
        self.ax.set_ylim(-lim, lim)

        self.canvas.draw()
        self.result.config(
            text=f"σ1 = {avg+R:.2f}   σ2 = {avg-R:.2f}   τmax = {R:.2f}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    StressThetaApp(root)
    root.mainloop()
