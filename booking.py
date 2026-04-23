import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from db import get_connection


class BookingWindow:
    def __init__(self, master):
        self.top = tk.Toplevel(master)
        self.top.title("Room Booking")
        self.top.geometry("1200x650")
        self.top.configure(bg="#f2f2f7")

        # ===============================
        # HEADER
        # ===============================
        header_frame = tk.Frame(self.top, bg="#3A4247", height=80)
        header_frame.pack(fill="x")

        header_label = tk.Label(
            header_frame,
            text="Hotel Room Booking System",
            font=("Segoe UI", 24, "bold"),
            fg="white",
            bg="#3A4247",  # FIXED
            pady=20
        )
        header_label.pack()

        # ===============================
        # MAIN CONTENT FRAME
        # ===============================
        main_frame = tk.Frame(self.top, bg="#f2f2f7")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        main_frame.grid_columnconfigure(1, weight=1)
        main_frame.grid_rowconfigure(0, weight=1)

        # ===============================
        # LEFT FORM CARD
        # ===============================
        form_card = tk.Frame(main_frame, bg="white", padx=20, pady=20)
        form_card.configure(highlightbackground="#dfe4ea", highlightthickness=1)
        form_card.grid(row=0, column=0, sticky="nw")

        title_label = tk.Label(
            form_card,
            text="Book a Room",
            font=("Segoe UI", 16, "bold"),
            bg="white",
            fg="#2f3542"
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        labels = ["Customer ID", "Room ID", "Check-In Date", "Check-Out Date", "Total Amount"]
        self.entries = {}

        for i, text in enumerate(labels):
            tk.Label(
                form_card,
                text=text,
                bg="white",
                fg="#2f3542",
                font=("Segoe UI", 11)
            ).grid(row=i + 1, column=0, sticky="w", pady=8)

            if "Date" in text:
                entry = DateEntry(
                    form_card,
                    width=18,
                    background="#3A4247",
                    foreground="white",
                    borderwidth=2,
                    date_pattern="yyyy-mm-dd"
                )
            else:
                entry = ttk.Entry(form_card, width=22)

            entry.grid(row=i + 1, column=1, pady=8, padx=5)
            self.entries[text] = entry

        self.cid = self.entries["Customer ID"]
        self.rid = self.entries["Room ID"]
        self.in_date = self.entries["Check-In Date"]
        self.out_date = self.entries["Check-Out Date"]
        self.amount = self.entries["Total Amount"]

        # ===============================
        # BUTTON ROW
        # ===============================
        button_frame = tk.Frame(form_card, bg="white")
        button_frame.grid(row=10, column=0, columnspan=2, pady=20)

        style = ttk.Style()
        style.configure("Custom.TButton", font=("Segoe UI", 11), padding=8)

        ttk.Button(button_frame, text="Book Room", style="Custom.TButton",
                   width=18, command=self.book).grid(row=0, column=0, padx=8)

        ttk.Button(button_frame, text="Clear", style="Custom.TButton",
                   width=18, command=self.clear).grid(row=0, column=1, padx=8)

        # ===============================
        # RIGHT TABLE CARD
        # ===============================
        table_card = tk.Frame(main_frame, bg="white", padx=10, pady=10)
        table_card.configure(highlightbackground="#dfe4ea", highlightthickness=1)
        table_card.grid(row=0, column=1, padx=20, sticky="nsew")

        table_title = tk.Label(
            table_card, text="Booking Records",
            font=("Segoe UI", 16, "bold"),
            bg="white", fg="#2f3542"
        )
        table_title.pack(pady=(0, 10))

        # ===============================
        # TABLE SETUP
        # ===============================
        columns = ("ID", "Customer ID", "Room ID", "Check-In", "Check-Out", "Amount")

        self.table = ttk.Treeview(table_card, columns=columns, show="headings")

        # STYLE
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))

        for col in columns:
            self.table.heading(col, text=col, anchor="center")
            self.table.column(col, anchor="center", width=150)

        scrollbar = ttk.Scrollbar(table_card, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.load()

    # ===============================
    # CLEAR INPUTS
    # ===============================
    def clear(self):
        for entry in self.entries.values():
            if isinstance(entry, DateEntry):
                entry.set_date("")
            else:
                entry.delete(0, tk.END)

    # ===============================
    # LOAD TABLE DATA
    # ===============================
    def load(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Booking")
        rows = cursor.fetchall()

        # Clear existing rows
        for item in self.table.get_children():
            self.table.delete(item)

        # Insert new rows
        for row in rows:
            self.table.insert("", tk.END, values=row)

    # ===============================
    # ROOM AVAILABILITY CHECK
    # ===============================
    def room_available(self, room_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT Status FROM Rooms WHERE RoomID=?", (room_id,))
        result = cursor.fetchone()

        if not result:
            return None  # Room not found

        return result[0] == "Available"

    # ===============================
    # BOOKING LOGIC
    # ===============================
    def book(self):
        cid = self.cid.get().strip()
        rid = self.rid.get().strip()
        checkin = self.in_date.get()
        checkout = self.out_date.get()
        amount = self.amount.get().strip()

        if not (cid and rid and checkin and checkout and amount):
            messagebox.showwarning("Missing Info", "Please fill all fields.")
            return

        if not amount.isdigit():
            messagebox.showwarning("Invalid Amount", "Amount must be numeric.")
            return

        available = self.room_available(rid)

        if available is None:
            messagebox.showerror("Error", "Room does not exist.")
            return

        if not available:
            messagebox.showwarning("Unavailable", "Room is already booked.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO Booking(CustomerID, RoomID, CheckIn, CheckOut, TotalAmount)
                VALUES (?, ?, ?, ?, ?)
            """, (cid, rid, checkin, checkout, amount))

            cursor.execute("UPDATE Rooms SET Status='Booked' WHERE RoomID=?", (rid,))
            conn.commit()

            messagebox.showinfo("Success", "Room booked successfully!")
            self.clear()
            self.load()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
