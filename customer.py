import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection


class CustomerWindow:
    def __init__(self, master):
        self.top = tk.Toplevel(master)
        self.top.title("Customer Management - Modern UI")
        self.top.geometry("1300x680")
        self.top.configure(bg="#f1f3f6")  # modern gray background

        # =====================================================================
        # HEADER
        # =====================================================================
        header = tk.Frame(self.top, bg="#2E3033", height=70)
        header.pack(fill="x")

        title = tk.Label(
            header, text="Customer Management",
            font=("Segoe UI", 26, "bold"), bg="#2E3033", fg="white"
        )
        title.pack(pady=12)

        # =====================================================================
        # MAIN WRAPPER
        # =====================================================================
        main = tk.Frame(self.top, bg="#f1f3f6")
        main.pack(fill="both", expand=True, padx=20, pady=20)

        # =====================================================================
        # LEFT PANEL (FORM)
        # =====================================================================
        form_card = tk.Frame(main, bg="white", bd=0, relief="flat", highlightthickness=1,
                             highlightbackground="#d0d0d0")
        form_card.pack(side="left", fill="y", padx=(0, 15))

        form_title = tk.Label(
            form_card, text="Customer Details", font=("Segoe UI", 14, "bold"),
            fg="#333", bg="white", pady=15
        )
        form_title.pack()

        form_body = tk.Frame(form_card, bg="white")
        form_body.pack(padx=20, pady=10)

        lbl_style = {"font": ("Segoe UI", 11), "bg": "white", "fg": "#333"}
        entry_style = {"font": ("Segoe UI", 11), "width": 30, "bd": 1, "relief": "solid"}

        fields = [
            ("Name", "name"),
            ("Father Name", "father"),
            ("Phone", "phone"),
            ("DOB (YYYY-MM-DD)", "dob"),
            ("Address", "address"),
            ("Nationality", "nat"),
        ]
        self.entries = {}

        row = 0
        for label, attr in fields:
            tk.Label(form_body, text=label, **lbl_style).grid(row=row, column=0, sticky="w", pady=7)
            entry = tk.Entry(form_body, **entry_style)
            entry.grid(row=row, column=1, pady=7)
            self.entries[attr] = entry
            row += 1

        # ---------------- Gender ----------------
        tk.Label(form_body, text="Gender", **lbl_style).grid(row=row, column=0, sticky="w", pady=7)
        self.gender = tk.StringVar()
        gender_frame = tk.Frame(form_body, bg="white")
        gender_frame.grid(row=row, column=1, sticky="w")

        for text, val in [("Male", "Male"), ("Female", "Female")]:
            ttk.Radiobutton(gender_frame, text=text, value=val, variable=self.gender).pack(side="left", padx=5)

        row += 1

        # =====================================================================
        # BUTTONS WITH HOVER EFFECT
        # =====================================================================
        btn_frame = tk.Frame(form_body, bg="white")
        btn_frame.grid(row=row, column=0, columnspan=2, pady=25)

        def modern_btn(name, color, command):
            btn = tk.Label(
                btn_frame, text=name, bg=color, fg="white",
                font=("Segoe UI", 11, "bold"),
                padx=18, pady=8, cursor="hand2"
            )
            btn.pack(side="left", padx=6)

            def on_enter(e): btn.config(bg=self.shade(color, -20))
            def on_leave(e): btn.config(bg=color)
            btn.bind("<Button-1>", lambda e: command())
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
            return btn

        modern_btn("Save", "#198754", self.save)
        modern_btn("Update", "#0d6efd", self.update)
        modern_btn("Delete", "#dc3545", self.delete)
        modern_btn("Clear", "#6c757d", self.clear_form)

        # =====================================================================
        # RIGHT PANEL (TABLE)
        # =====================================================================
        table_card = tk.Frame(main, bg="white", bd=0, relief="flat", highlightthickness=1,
                              highlightbackground="#d0d0d0")
        table_card.pack(side="right", fill="both", expand=True)

        table_title = tk.Label(
            table_card, text="Customer Records",
            font=("Segoe UI", 14, "bold"),
            bg="white", fg="#333", pady=10
        )
        table_title.pack()

        table_frame = tk.Frame(table_card, bg="white")
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Scrollbars
        v_scroll = ttk.Scrollbar(table_frame, orient="vertical")
        h_scroll = ttk.Scrollbar(table_frame, orient="horizontal")

        self.columns = ("CustomerID", "Name", "FatherName", "Gender", "Phone", "DOB", "Address", "Nationality")

        style = ttk.Style()
        style.configure("Custom.Treeview", font=("Segoe UI", 11), rowheight=28)
        style.configure("Custom.Treeview.Heading", font=("Segoe UI", 12, "bold"))

        self.table = ttk.Treeview(
            table_frame, columns=self.columns, show="headings",
            style="Custom.Treeview",
            yscrollcommand=v_scroll.set,
            xscrollcommand=h_scroll.set
        )

        v_scroll.config(command=self.table.yview)
        h_scroll.config(command=self.table.xview)
        v_scroll.pack(side="right", fill="y")
        h_scroll.pack(side="bottom", fill="x")

        headings = [
            ("CustomerID", "ID", 70),
            ("Name", "Name", 160),
            ("FatherName", "Father", 160),
            ("Gender", "Gender", 90),
            ("Phone", "Phone", 130),
            ("DOB", "DOB", 120),
            ("Address", "Address", 260),
            ("Nationality", "Nationality", 140)
        ]

        for col, label, width in headings:
            self.table.heading(col, text=label)
            self.table.column(col, width=width, anchor="center")

        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.fill_fields)

        self.load()

    # =====================================================================
    # SUPPORT FUNCTION FOR HOVER SHADING
    # =====================================================================
    def shade(self, hex_color, amount=20):
        hex_color = hex_color.replace("#", "")
        r = max(0, min(255, int(hex_color[0:2], 16) + amount))
        g = max(0, min(255, int(hex_color[2:4], 16) + amount))
        b = max(0, min(255, int(hex_color[4:6], 16) + amount))
        return f"#{r:02x}{g:02x}{b:02x}"

    # =====================================================================
    # LOGIC FUNCTIONS (UNCHANGED)
    # =====================================================================
    def load(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT CustomerID, Name, FatherName, Gender, Phone, DOB, Address, Nationality FROM Customer ORDER BY CustomerID DESC")
        rows = cursor.fetchall()
        conn.close()

        self.table.delete(*self.table.get_children())
        for row in rows:
            self.table.insert("", "end", values=row)

    def fill_fields(self, event):
        selected = self.table.selection()
        if not selected: return
        vals = self.table.item(selected[0])["values"]

        self.entries["name"].delete(0, tk.END); self.entries["name"].insert(0, vals[1])
        self.entries["father"].delete(0, tk.END); self.entries["father"].insert(0, vals[2])
        self.gender.set(vals[3])
        self.entries["phone"].delete(0, tk.END); self.entries["phone"].insert(0, vals[4])
        self.entries["dob"].delete(0, tk.END); self.entries["dob"].insert(0, vals[5])
        self.entries["address"].delete(0, tk.END); self.entries["address"].insert(0, vals[6])
        self.entries["nat"].delete(0, tk.END); self.entries["nat"].insert(0, vals[7])

    def save(self):
        if not self.entries["name"].get() or not self.entries["phone"].get():
            messagebox.showwarning("Warning", "Name and Phone are required.")
            return
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Customer(Name, FatherName, Gender, Phone, DOB, Address, Nationality) VALUES (?, ?, ?, ?, ?, ?, ?)",
                       (self.entries["name"].get(), self.entries["father"].get(), self.gender.get(),
                        self.entries["phone"].get(), self.entries["dob"].get(),
                        self.entries["address"].get(), self.entries["nat"].get()))
        conn.commit(); conn.close()
        messagebox.showinfo("Success", "Customer added successfully!")
        self.load(); self.clear_form()

    def update(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a customer to update.")
            return
        cid = self.table.item(selected[0])["values"][0]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE Customer SET Name=?, FatherName=?, Gender=?, Phone=?, DOB=?, Address=?, Nationality=? WHERE CustomerID=?",
            (self.entries["name"].get(), self.entries["father"].get(), self.gender.get(),
             self.entries["phone"].get(), self.entries["dob"].get(),
             self.entries["address"].get(), self.entries["nat"].get(), cid))
        conn.commit(); conn.close()
        messagebox.showinfo("Updated", "Customer updated successfully!")
        self.load(); self.clear_form()

    def delete(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showerror("Error", "Select a customer to delete.")
            return
        cid = self.table.item(selected[0])["values"][0]
        if not messagebox.askyesno("Confirm", "Are you sure?"):
            return
        conn = get_connection(); cursor = conn.cursor()
        cursor.execute("DELETE FROM Customer WHERE CustomerID=?", (cid,))
        conn.commit(); conn.close()
        messagebox.showinfo("Deleted", "Customer deleted!")
        self.load(); self.clear_form()

    def clear_form(self):
        for e in self.entries.values(): e.delete(0, tk.END)
        self.gender.set("")
