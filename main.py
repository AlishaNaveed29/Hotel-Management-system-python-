import tkinter as tk
from tkinter import font
from tkinter import Canvas
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageTk

from customer import CustomerWindow
from rooms import RoomWindow
from booking import BookingWindow

# =====================================================
# COLORS
# =====================================================

BG_MAIN = "#D7D2CC"
BG_SIDEBAR = "#2E3033"
BG_CARD = "#FFFFFF"
BG_HOVER = "#3A4247"

TEXT_PRIMARY = "#2E3033"
TEXT_LIGHT = "#4A5A66"

ACCENT_BLUE = "#1E4F68"
ACCENT_TEAL = "#4FA8A1"
ACCENT_GOLD = "#D9C8A8"

LOGOUT_RED = "#C7634F"


class HotelDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1200x760")
        self.root.minsize(900, 600)
        self.root.configure(bg=BG_MAIN)

        # Fonts
        self.default_family = "Poppins" if "Poppins" in font.families() else "Helvetica"
        self.header_font = font.Font(family=self.default_family, size=22, weight="bold")
        self.sub_font = font.Font(family=self.default_family, size=12, weight="bold")

        # ====================== TOP BAR WITH BACKGROUND IMAGE ======================
        self.header_img_raw = Image.open("hotel bg.jpg")  # FIXED PATH
        self.header_img = None

        self.topbar = tk.Frame(self.root, height=140, bg=BG_SIDEBAR)
        self.topbar.pack(fill="x", side="top")

        self.header_bg_label = tk.Label(self.topbar)
        self.header_bg_label.place(relx=0, rely=0, relwidth=1, relheight=1)

        def resize_header_bg(event=None):
            w = self.topbar.winfo_width()
            h = self.topbar.winfo_height()
            if w < 10 or h < 10:
                return
            resized = self.header_img_raw.resize((w, h), Image.LANCZOS)
            self.header_img = ImageTk.PhotoImage(resized)
            self.header_bg_label.config(image=self.header_img)

        self.root.bind("<Configure>", resize_header_bg)

        title = tk.Label(
            self.topbar,
            text="🏨   HOTEL MANAGEMENT SYSTEM",
            bg="#000000",
            fg="white",
            font=self.header_font,
            padx=20,
            pady=10
        )
        title.place(relx=0.02, rely=0.25)

        # ====================== SIDEBAR ======================
        self.sidebar = tk.Frame(self.root, bg=BG_SIDEBAR, width=260)
        self.sidebar.pack(fill="y", side="left")

        menu_items = [
            ("🏠   Dashboard", self.show_dashboard),
            ("👤   Add Customer", self.open_customer),
            ("🛏️  Manage Rooms", self.open_rooms),
            ("📝   New Booking", self.open_booking)
        ]

        for text, cmd in menu_items:
            btn = tk.Button(
                self.sidebar,
                text=text,
                bg=BG_SIDEBAR,
                fg="#E6E6E6",
                bd=0,
                anchor="w",
                font=self.sub_font,
                padx=22, pady=14,
                activebackground=BG_HOVER,
                command=cmd
            )
            btn.pack(fill="x", pady=2)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=BG_HOVER))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=BG_SIDEBAR))

        logout = tk.Button(
            self.sidebar,
            text="🚪   Logout",
            bg=LOGOUT_RED,
            fg="white",
            bd=0,
            anchor="w",
            padx=22, pady=12,
            font=self.sub_font,
            activebackground="#B85644",
            command=self.root.destroy
        )
        logout.pack(fill="x", side="bottom", pady=12)

        # MAIN CONTENT
        self.main_frame = tk.Frame(self.root, bg=BG_MAIN)
        self.main_frame.pack(expand=True, fill="both", side="left")

        self.fig = None
        self.ax = None
        self.canvas_fig = None
        self.gauge_canvas = None

        self.show_dashboard()

    # ------------------------------------------------------
    def show_dashboard(self):
        for w in self.main_frame.winfo_children():
            w.destroy()

        header = tk.Label(
            self.main_frame,
            text="Dashboard Overview",
            bg=BG_MAIN,
            fg=TEXT_PRIMARY,
            font=self.header_font
        )
        header.pack(pady=(20, 8), anchor="n")

        # ====================== STAT CARDS ======================
        stat_frame = tk.Frame(self.main_frame, bg=BG_MAIN)
        stat_frame.pack(fill="x", padx=20, pady=(6, 20))

        stat_frame.columnconfigure(0, weight=1)
        stat_frame.columnconfigure(1, weight=1)
        stat_frame.columnconfigure(2, weight=1)

        stats = [
            ("👥 Today Arrival", "340"),
            ("🚗 Today Departure", "234"),
            ("📘 Total Booked", "421")
        ]

        for idx, (title, value) in enumerate(stats):
            card = tk.Frame(
                stat_frame,
                bg=BG_CARD,
                highlightbackground="#C8C3BD",
                highlightthickness=2,
                padx=14, pady=14
            )
            card.grid(row=0, column=idx, padx=12, sticky="nsew")

            tk.Label(card, text=title, bg=BG_CARD, fg=TEXT_LIGHT, font=self.sub_font)\
                .pack(anchor="w", pady=(0, 4))

            tk.Label(card, text=value, bg=BG_CARD, fg=TEXT_PRIMARY,
                     font=(self.default_family, 28, "bold"))\
                .pack(anchor="w")

        # ====================== BOTTOM ======================
        bottom_frame = tk.Frame(self.main_frame, bg=BG_MAIN)
        bottom_frame.pack(fill="both", expand=True, padx=20, pady=6)

        # LEFT GRAPH
        graph_frame = tk.Frame(bottom_frame, bg=BG_CARD,
                               highlightbackground="#C8C3BD", highlightthickness=2)
        graph_frame.pack(side="left", fill="both", expand=True, padx=12, pady=12)

        tk.Label(graph_frame, text="📊 Revenue Statistics",
                 bg=BG_CARD, fg=TEXT_PRIMARY, font=(self.default_family, 14, "bold"))\
            .pack(pady=8)

        graph_container = tk.Frame(graph_frame, bg=BG_CARD)
        graph_container.pack(fill="both", expand=True, padx=10, pady=8)

        self.create_revenue_graph(graph_container)

        # CENTER GAUGE
        gauge_frame = tk.Frame(bottom_frame, bg=BG_CARD,
                               highlightbackground="#C8C3BD", highlightthickness=2,
                               width=330)
        gauge_frame.pack(side="left", fill="y", padx=12, pady=12)
        gauge_frame.pack_propagate(False)

        tk.Label(gauge_frame, text="⭐ Customer Satisfaction",
                 bg=BG_CARD, fg=TEXT_PRIMARY, font=(self.default_family, 14, "bold"))\
            .pack(pady=8)

        gauge_container = tk.Frame(gauge_frame, bg=BG_CARD)
        gauge_container.pack(fill="both", expand=True, padx=10, pady=6)

        self.gauge_canvas = Canvas(gauge_container, bg=BG_CARD, highlightthickness=0)
        self.gauge_canvas.pack(fill="both", expand=True)

        self.gauge_canvas.bind("<Configure>", lambda e: self.draw_gauge_dynamic(self.gauge_canvas, 4.18))

    # -------------------------
    def create_revenue_graph(self, container):
        x = np.arange(1, 10)
        np.random.seed(42)
        y1 = np.random.randint(45, 90, len(x))
        y2 = np.random.randint(30, 70, len(x))

        self.fig, self.ax = plt.subplots(figsize=(6, 2.5), dpi=100)

        self.ax.plot(x, y1, linewidth=2.5, label="Revenue A", color="#1E4F68")
        self.ax.plot(x, y2, linewidth=2.5, linestyle="--", label="Revenue B", color="#D9C8A8")

        self.ax.set_facecolor(BG_CARD)
        self.fig.patch.set_facecolor(BG_CARD)

        self.ax.tick_params(colors=TEXT_PRIMARY)
        for spine in self.ax.spines.values():
            spine.set_color(TEXT_PRIMARY)

        self.ax.set_title("Last 10 Days Revenue", color=TEXT_PRIMARY)
        self.ax.set_xlabel("Days", color=TEXT_LIGHT)
        self.ax.set_ylabel("Revenue (USD)", color=TEXT_LIGHT)
        self.ax.legend(facecolor=BG_MAIN, edgecolor=TEXT_PRIMARY)

        self.fig.tight_layout()

        self.canvas_fig = FigureCanvasTkAgg(self.fig, master=container)
        self.canvas_fig.get_tk_widget().pack(fill="both", expand=True)

    # -------------------------
    def draw_gauge_dynamic(self, canvas, value):
        canvas.delete("all")
        w, h = canvas.winfo_width(), canvas.winfo_height()
        if w <= 10 or h <= 10:
            return

        cx = w // 2
        cy = int(h * 0.45)
        r = int(min(w, h) * 0.38)

        start_deg = 140
        total_extent = 260
        thickness = max(12, int(r * 0.18))

        canvas.create_arc(
            cx - r, cy - r, cx + r, cy + r,
            start=start_deg, extent=total_extent,
            style="arc", width=thickness, outline="#C8C3BD"
        )

        pct = max(0.0, min(1.0, value / 5.0))

        canvas.create_arc(
            cx - r, cy - r, cx + r, cy + r,
            start=start_deg, extent=total_extent * pct,
            style="arc", width=thickness, outline=ACCENT_GOLD
        )

        angle = start_deg + total_extent * pct
        rad = angle * np.pi / 180
        nx = cx + r * 0.75 * np.cos(rad)
        ny = cy - r * 0.75 * np.sin(rad)

        canvas.create_line(cx, cy, nx, ny, width=3, fill=TEXT_PRIMARY)
        canvas.create_oval(cx - 8, cy - 8, cx + 8, cy + 8,
                           fill=TEXT_PRIMARY, outline="")

        canvas.create_text(cx, cy + r * 0.45,
                           text=f"{value:.2f} / 5",
                           font=("Helvetica", 14, "bold"),
                           fill=TEXT_PRIMARY)

        canvas.create_text(cx, cy + r * 0.63,
                           text="Satisfaction Score",
                           font=("Helvetica", 10),
                           fill=TEXT_LIGHT)

    def open_customer(self):
        CustomerWindow(self.root)

    def open_rooms(self):
        RoomWindow(self.root)

    def open_booking(self):
        BookingWindow(self.root)


if __name__ == "__main__":
    root = tk.Tk()
    app = HotelDashboard(root)
    root.mainloop()
