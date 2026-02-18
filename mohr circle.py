import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MohrCircleApp:
    def __init__(self, root):
        self.root = root
        root.title("Mohr's Circle")
        root.geometry("900x700")

        self.entries = {}
        self.build_ui()
        self.build_plot()
        self.draw()

    def build_ui(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill=tk.X)

        self.add_input(frame, "σx", -80, 0)
        self.add_input(frame, "σy", 50, 2)
        self.add_input(frame, "τxy", -25, 4)

        ttk.Button(frame, text="Draw", command=self.draw)\
            .grid(row=0, column=6, padx=10)

        self.result = ttk.Label(self.root, font=("Arial", 11))
        self.result.pack(pady=5)

    def add_input(self, parent, name, default, col):
        ttk.Label(parent, text=f"{name} (MPa):").grid(row=0, column=col)
        e = ttk.Entry(parent, width=7)
        e.insert(0, str(default))
        e.grid(row=0, column=col + 1)
        self.entries[name] = e

    def build_plot(self):
        self.fig, self.ax = plt.subplots(figsize=(6, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def draw(self):
        try:
            sx = float(self.entries["σx"].get())
            sy = float(self.entries["σy"].get())
            txy = float(self.entries["τxy"].get())
        except ValueError:
            return

        avg = (sx + sy) / 2
        R = np.sqrt(((sx - sy) / 2) ** 2 + txy ** 2)

        s1, s2 = avg + R, avg - R
        theta_p = 0.5 * np.degrees(np.arctan2(2 * txy, sx - sy))

        ang = np.linspace(0, 2 * np.pi, 400)
        sigma = avg + R * np.cos(ang)
        tau = R * np.sin(ang)

        self.ax.clear()
        self.ax.plot(sigma, tau, linewidth=2)
        self.ax.axhline(0)
        self.ax.axvline(0)

        self.ax.scatter([sx, sy], [txy, -txy], label="Original")
        self.ax.scatter([s1, s2], [0, 0], label="Principal")
        self.ax.scatter([avg, avg], [R, -R], label="τmax")
        self.ax.scatter(avg, 0)

        self.ax.set_aspect('equal', adjustable='box')
        self.ax.set(xlabel="Normal Stress σ (MPa)",
                    ylabel="Shear Stress τ (MPa)",
                    title="Mohr's Circle")
        self.ax.grid()
        self.ax.legend()

        lim = 1.2 * max(abs(s1), abs(s2), abs(R))
        self.ax.set_xlim(avg - lim, avg + lim)
        self.ax.set_ylim(-lim, lim)

        self.canvas.draw()
        self.result.config(
            text=f"σ1 = {s1:.2f}   σ2 = {s2:.2f}   τmax = {R:.2f}   θp = {theta_p:.2f}°"
        )


if __name__ == "__main__":
    root = tk.Tk()
    MohrCircleApp(root)
    root.mainloop()
