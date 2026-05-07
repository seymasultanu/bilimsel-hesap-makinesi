import tkinter.messagebox as mb

import customtkinter as ctk
import matplotlib
import numpy as np
import sympy as sp

matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Renk paleti — krem / şampanya altını / lacivert
BG       = "#FAF6F0"
DISPLAY  = "#2D3E50"
GOLD     = "#C9A961"
GOLD_HV  = "#B69850"
GOLD_TXT = "#F5C76A"
SAGE     = "#C8D5C8"
SAGE_HV  = "#B0C0B0"
WHITE    = "#FFFFFF"
WHITE_HV = "#EFE9DD"
NAVY     = "#2D3E50"
NAVY_HV  = "#1F2D3A"
BORDER   = "#E5DECF"

ctk.set_appearance_mode("light")


class BilimselHesapMakinesi(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Bilimsel Hesap Makinesi")
        self.geometry("1150x680")
        self.minsize(1050, 620)
        self.configure(fg_color=BG)

        self.expression = ""

        self._build_layout()

    # ------------------------------------------------------------------ layout
    def _build_layout(self):
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=4)
        self.grid_rowconfigure(0, weight=1)

        left = ctk.CTkFrame(self, fg_color=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(20, 10), pady=20)

        right = ctk.CTkFrame(self, fg_color=BG)
        right.grid(row=0, column=1, sticky="nsew", padx=(10, 20), pady=20)

        self._build_keypad(left)
        self._build_function_panel(right)

    def _build_keypad(self, parent):
        header = ctk.CTkLabel(
            parent, text="Bilimsel Hesap Makinesi",
            font=("Segoe UI", 20, "bold"), text_color=NAVY,
        )
        header.pack(anchor="w", pady=(0, 10))

        self.display = ctk.CTkLabel(
            parent, text="0",
            font=("Consolas", 30, "bold"),
            fg_color=DISPLAY, text_color=GOLD_TXT,
            corner_radius=14, height=90,
            anchor="e", padx=18,
        )
        self.display.pack(fill="x", pady=(0, 14))

        btns = ctk.CTkFrame(parent, fg_color=BG)
        btns.pack(fill="both", expand=True)

        rows = [
            [("sin", "sci"), ("cos", "sci"), ("tan", "sci"), ("log", "sci"), ("ln", "sci")],
            [("π",   "sci"), ("e",   "sci"), ("x²",  "sci"), ("√",   "sci"), ("x^y", "sci")],
            [("(",   "op"),  (")",   "op"),  ("C",   "fn"),  ("⌫",   "fn"),  ("÷",   "op")],
            [("7",   "num"), ("8",   "num"), ("9",   "num"), ("×",   "op"),  ("−",   "op")],
            [("4",   "num"), ("5",   "num"), ("6",   "num"), ("+",   "op"),  ("=",   "fn")],
            [("1",   "num"), ("2",   "num"), ("3",   "num"), ("0",   "num"), (".",   "num")],
        ]

        for r in range(len(rows)):
            btns.grid_rowconfigure(r, weight=1)
        for c in range(5):
            btns.grid_columnconfigure(c, weight=1)

        for r, row in enumerate(rows):
            for c, (text, cat) in enumerate(row):
                colors = self._colors_for(cat)
                ctk.CTkButton(
                    btns, text=text,
                    font=("Segoe UI", 17, "bold"),
                    corner_radius=12, height=52,
                    command=lambda t=text: self._on_button(t),
                    **colors,
                ).grid(row=r, column=c, padx=4, pady=4, sticky="nsew")

    def _colors_for(self, cat):
        if cat == "num":
            return dict(fg_color=WHITE, hover_color=WHITE_HV,
                        text_color=NAVY, border_width=1, border_color=BORDER)
        if cat == "op":
            return dict(fg_color=GOLD, hover_color=GOLD_HV, text_color=WHITE)
        if cat == "sci":
            return dict(fg_color=SAGE, hover_color=SAGE_HV, text_color=NAVY)
        return dict(fg_color=NAVY, hover_color=NAVY_HV, text_color=GOLD_TXT)

    def _build_function_panel(self, parent):
        title = ctk.CTkLabel(
            parent, text="Fonksiyon Analizi",
            font=("Segoe UI", 20, "bold"), text_color=NAVY,
        )
        title.pack(anchor="w", pady=(0, 10))

        in_frame = ctk.CTkFrame(parent, fg_color=BG)
        in_frame.pack(fill="x")

        ctk.CTkLabel(
            in_frame, text="f(x) =",
            font=("Segoe UI", 16, "bold"), text_color=NAVY,
        ).pack(side="left", padx=(0, 10))

        self.fx_entry = ctk.CTkEntry(
            in_frame, font=("Consolas", 16),
            fg_color=WHITE, text_color=NAVY,
            border_color=GOLD, border_width=2,
            corner_radius=10, height=44,
        )
        self.fx_entry.pack(side="left", fill="x", expand=True)
        self.fx_entry.insert(0, "x**2")

        btn_frame = ctk.CTkFrame(parent, fg_color=BG)
        btn_frame.pack(fill="x", pady=10)

        for txt, cmd in [
            ("Türev al",   self.compute_derivative),
            ("İntegral al", self.compute_integral),
            ("Grafik çiz",  self.plot_function),
        ]:
            ctk.CTkButton(
                btn_frame, text=txt, command=cmd,
                font=("Segoe UI", 14, "bold"),
                fg_color=NAVY, hover_color=NAVY_HV, text_color=GOLD_TXT,
                corner_radius=10, height=44,
            ).pack(side="left", padx=4, fill="x", expand=True)

        self.result_label = ctk.CTkLabel(
            parent, text="Sonuç burada görünecek",
            font=("Consolas", 14), text_color=NAVY,
            fg_color=WHITE, corner_radius=8,
            height=50, anchor="w", padx=14,
        )
        self.result_label.pack(fill="x")

        self.fig, self.ax = plt.subplots(figsize=(5, 4), dpi=92)
        self.fig.patch.set_facecolor(BG)
        self._reset_axes()

        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, pady=(10, 0))
        self.canvas.draw()

    def _reset_axes(self):
        self.ax.clear()
        self.ax.set_facecolor(WHITE)
        self.ax.grid(True, alpha=0.3, linestyle="--")
        self.ax.axhline(0, color="#888", linewidth=0.8)
        self.ax.axvline(0, color="#888", linewidth=0.8)
        self.ax.tick_params(colors=NAVY)
        for spine in self.ax.spines.values():
            spine.set_color("#CCCCCC")

    # --------------------------------------------------------- keypad actions
    def _on_button(self, text):
        if text == "C":
            self.expression = ""
            self._refresh_display()
            return
        if text == "⌫":
            self.expression = self.expression[:-1]
            self._refresh_display()
            return
        if text == "=":
            self._evaluate()
            return

        token_map = {
            "x²": "²",
            "√":  "√(",
            "sin": "sin(",
            "cos": "cos(",
            "tan": "tan(",
            "log": "log(",
            "ln":  "ln(",
            "x^y": "^",
        }
        self.expression += token_map.get(text, text)
        self._refresh_display()

    def _refresh_display(self):
        self.display.configure(text=self.expression or "0")

    # Sympy'nin tanımadığı sembolleri burada eşleyeceğiz
    _SYMPY_LOCALS = {"log10": lambda x: sp.log(x, 10)}

    def _to_sympy(self, s: str) -> str:
        # Sıralama önemli: önce ln'i koru, sonra log → log10, sonra ln'i geri al
        s = s.replace("ln(", "_LN_(")
        s = s.replace("log(", "log10(")
        s = s.replace("_LN_(", "log(")
        s = s.replace("×", "*").replace("÷", "/").replace("−", "-")
        s = s.replace("π", "pi").replace("²", "**2")
        s = s.replace("√", "sqrt").replace("^", "**")
        return s

    def _parse(self, s: str):
        return sp.sympify(self._to_sympy(s), locals=self._SYMPY_LOCALS)

    def _evaluate(self):
        if not self.expression:
            return
        try:
            expr = self._parse(self.expression)
            result = expr.evalf()
            # Tam sayı gibi görünüyorsa ondalığı sadeleştir
            try:
                f = float(result)
                if f.is_integer():
                    self.expression = str(int(f))
                else:
                    self.expression = f"{f:.10g}"
            except (TypeError, ValueError):
                self.expression = str(result)
            self._refresh_display()
        except Exception as e:
            mb.showerror("Hata", f"Geçersiz ifade:\n{e}")

    # ----------------------------------------------------- function analysis
    def compute_derivative(self):
        try:
            x = sp.Symbol("x")
            f = self._parse(self.fx_entry.get())
            d = sp.simplify(sp.diff(f, x))
            self.result_label.configure(text=f"f'(x) = {d}")
        except Exception as e:
            mb.showerror("Hata", f"Türev hesaplanamadı:\n{e}")

    def compute_integral(self):
        try:
            x = sp.Symbol("x")
            f = self._parse(self.fx_entry.get())
            i = sp.integrate(f, x)
            self.result_label.configure(text=f"∫ f(x) dx = {i} + C")
        except Exception as e:
            mb.showerror("Hata", f"İntegral hesaplanamadı:\n{e}")

    def plot_function(self):
        try:
            x = sp.Symbol("x")
            f = self._parse(self.fx_entry.get())
            f_num = sp.lambdify(x, f, modules=["numpy"])

            xs = np.linspace(-10, 10, 800)
            with np.errstate(all="ignore"):
                ys = np.array(f_num(xs), dtype=float)
            # Tan vs. asimptotlardaki uçuşan değerleri kırp
            ys = np.where(np.abs(ys) > 1e3, np.nan, ys)

            self._reset_axes()
            self.ax.plot(xs, ys, color=GOLD, linewidth=2.4, label=f"f(x) = {f}")
            self.ax.legend(loc="upper left", framealpha=0.92, fontsize=10)
            self.ax.set_title("Fonksiyon Grafiği", color=NAVY,
                              fontsize=13, fontweight="bold", pad=10)
            self.canvas.draw()
        except Exception as e:
            mb.showerror("Hata", f"Grafik çizilemedi:\n{e}")


if __name__ == "__main__":
    app = BilimselHesapMakinesi()
    app.mainloop()
