# dashboard.py
import tkinter as tk
from tkinter import ttk

class HotelDashboard(tk.Toplevel):
    def __init__(self):
        super().__init__()

        self.title("SunRise Hotel // Dashboard")
        self.geometry("1100x650")
        self.resizable(False, False)
        self.config(bg="#F5F7FB")

        # ---------------- SIDEBAR ----------------
        sidebar = tk.Frame(self, bg="#2C3E50", width=220)
        sidebar.pack(side="left", fill="y")

        tk.Label(sidebar, text="SUNRISE HOTEL",
                 font=("Arial", 16, "bold"),
                 bg="#2C3E50", fg="white").pack(pady=25)

        # Sidebar buttons
        menu_items = [
            "Dashboard",
            "Customer Details",
            "Room Booking",
            "Available Rooms",
            "Manage Rooms",
            "Log Out"
        ]

        for item in menu_items:
            tk.Button(sidebar,
                      text=item,
                      width=20,
                      bg="#34495E",
                      fg="white",
                      activebackground="#1ABC9C",
                      font=("Arial", 12),
                      bd=0,
                      command=lambda t=item: self.switch_page(t)
                      ).pack(pady=8)

        # ---------------- MAIN CONTENT ----------------
        self.content = tk.Frame(self, bg="white")
        self.content.pack(expand=True, fill="both")

        self.load_dashboard()

    # ---------- HOME DASHBOARD UI ----------
    def load_dashboard(self):
        for w in self.content.winfo_children():
            w.destroy()

        title = tk.Label(self.content,
                         text="Dashboard Overview",
                         font=("Arial", 22, "bold"),
                         bg="white",
                         fg="#2C3E50")
        title.pack(pady=20)

        # ---- Statistic Cards (Arrival, Departure, Booked) ----
        card_frame = tk.Frame(self.content, bg="white")
        card_frame.pack(pady=10)

        def stat_card(parent, title, value):
            frame = tk.Frame(parent, bg="#FFFFFF", width=200, height=120,
                             highlightthickness=1, highlightbackground="#E0E0E0")
            frame.pack_propagate(False)
            tk.Label(frame, text=title, font=("Arial", 12, "bold"), bg="white").pack(pady=5)
            tk.Label(frame, text=value, font=("Arial", 22, "bold"),
                     fg="#3498DB", bg="white").pack()
            frame.pack(side="left", padx=20)

        stat_card(card_frame, "Today Arrival", "340")
        stat_card(card_frame, "Today Departure", "234")
        stat_card(card_frame, "Total Booked", "421")

        # ---- Customer Satisfaction Gauge (simple placeholder) ----
        tk.Label(self.content,
                 text="Customer Satisfaction Score: 4.18 / 5",
                 font=("Arial", 16, "bold"),
                 bg="white",
                 fg="#2C3E50").pack(pady=30)

    # ---------- PAGE SWITCH ----------
def switch_page(self, text):

    # Clear content frame
    for w in self.content.winfo_children():
        w.destroy()

    # Dashboard loads the real dashboard screen
    if text == "Dashboard":
        self.load_dashboard()
        return

    # Logout closes window
    if text == "Log Out":
        self.destroy()
        return

    # Default page text for other menu buttons
    tk.Label(self.content,
             text=text,
             font=("Arial", 22, "bold"),
             bg="white",
             fg="#2C3E50").pack(pady=40)

