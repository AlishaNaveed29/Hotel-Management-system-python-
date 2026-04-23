import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from db import get_connection
import os

class RoomWindow:
    def __init__(self, master):
        self.top = tk.Toplevel(master)
        self.top.title("Room Management")
        self.top.geometry("1200x620")
        self.top.configure(bg="#2E3033")

        # --------- STYLING ---------
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", font=("Segoe UI", 11), background="white")
        style.configure("TEntry", font=("Segoe UI", 11), padding=5)
        style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6)
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

        # ---------- LEFT CARD ----------
        card = tk.Frame(self.top, bg="white", bd=0)
        card.place(relx=0.02, rely=0.05, relwidth=0.42, relheight=0.9)

        title = tk.Label(card, text="Room Management",
                         font=("Segoe UI", 16, "bold"), bg="white")
        title.pack(pady=(15, 10))

        form = tk.Frame(card, bg="white")
        form.pack(pady=10)

        # ---------- FORM ----------
        ttk.Label(form, text="Room Number").grid(row=0, column=0, sticky="w", pady=10, padx=10)
        self.room_no = ttk.Entry(form, width=28)
        self.room_no.grid(row=0, column=1, pady=10, padx=10)

        ttk.Label(form, text="Room Type").grid(row=1, column=0, sticky="w", pady=10, padx=10)
        self.type = ttk.Combobox(form, values=["Single", "Double", "Deluxe"],
                                 state="readonly", width=26)
        self.type.grid(row=1, column=1, pady=10, padx=10)

        ttk.Label(form, text="Price").grid(row=2, column=0, sticky="w", pady=10, padx=10)
        self.price = ttk.Entry(form, width=28)
        self.price.grid(row=2, column=1, pady=10, padx=10)

        ttk.Label(form, text="Status").grid(row=3, column=0, sticky="w", pady=10, padx=10)
        self.status = ttk.Entry(form, width=28)
        self.status.grid(row=3, column=1, pady=10, padx=10)

        # ---------- BUTTONS ----------
        btn_frame = tk.Frame(card, bg="white")
        btn_frame.pack(pady=20)

        ttk.Button(btn_frame, text="Add Room", command=self.add).grid(row=0, column=0, padx=6)
        ttk.Button(btn_frame, text="Update Room", command=self.update).grid(row=0, column=1, padx=6)
        ttk.Button(btn_frame, text="Delete Room", command=self.delete).grid(row=0, column=2, padx=6)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).grid(row=0, column=3, padx=6)

        # ---------- TABLE WITH SCROLLBARS ----------
        table_frame = tk.Frame(self.top, bg="#dfe6f3")
        table_frame.place(relx=0.45, rely=0.05, relwidth=0.53, relheight=0.55)

        scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        scroll_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)

        self.table = ttk.Treeview(
            table_frame,
            columns=("ID", "Room", "Type", "Price", "Status"),
            show="headings",
            height=15,
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        scroll_y.config(command=self.table.yview)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        scroll_x.config(command=self.table.xview)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

        self.table.heading("ID", text="ID")
        self.table.heading("Room", text="Room")
        self.table.heading("Type", text="Type")
        self.table.heading("Price", text="Price")
        self.table.heading("Status", text="Status")

        self.table.column("ID", width=80, anchor="center")
        self.table.column("Room", width=140, anchor="center")
        self.table.column("Type", width=140, anchor="center")
        self.table.column("Price", width=120, anchor="center")
        self.table.column("Status", width=160, anchor="center")

        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.fill_form)

        self.selected_id = None

        # ---------- ROOM GALLERY ----------
        self.create_gallery()

        # ---------- LOAD DATA ----------
        self.load()

    # ------------------------------------------------------------
    def create_gallery(self):
        gallery = tk.Frame(self.top, bg="#2E3033")
        gallery.place(relx=0.45, rely=0.62, relwidth=0.53, relheight=0.33)

        def load_img(filename, size):
            path = os.path.abspath(filename)
            if os.path.exists(path):
                img = Image.open(path)
                img = img.resize(size, Image.LANCZOS)
                return ImageTk.PhotoImage(img)
            return None

        single = load_img("single.jpg", (180, 120))
        double = load_img("double.jpg", (180, 120))
        deluxe = load_img("deluxe.jpg", (180, 120))

        # Single
        tk.Label(gallery, image=single, bg="#2E3033").grid(row=0, column=0, padx=20, pady=5)
        tk.Label(gallery, text="Single Room\n$50", fg="white", bg="#2E3033",
                 font=("Segoe UI", 12, "bold")).grid(row=1, column=0)

        # Double
        tk.Label(gallery, image=double, bg="#2E3033").grid(row=0, column=1, padx=20, pady=5)
        tk.Label(gallery, text="Double Room\n$80", fg="white", bg="#2E3033",
                 font=("Segoe UI", 12, "bold")).grid(row=1, column=1)

        # Deluxe
        tk.Label(gallery, image=deluxe, bg="#2E3033").grid(row=0, column=2, padx=20, pady=5)
        tk.Label(gallery, text="Deluxe Room\n$120", fg="white", bg="#2E3033",
                 font=("Segoe UI", 12, "bold")).grid(row=1, column=2)

        self.gallery_refs = [single, double, deluxe]  # prevent garbage collection

    # ------------------------------------------------------------
    def load(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Rooms")
        rows = cursor.fetchall()

        for i in self.table.get_children():
            self.table.delete(i)

        for r in rows:
            self.table.insert("", tk.END, values=r)

    # ------------------------------------------------------------
    def fill_form(self, event):
        selected = self.table.focus()
        if not selected:
            return

        values = self.table.item(selected)["values"]
        if not values:
            return

        self.selected_id = values[0]
        self.room_no.delete(0, tk.END)
        self.room_no.insert(0, values[1])

        self.type.set(values[2])
        self.price.delete(0, tk.END)
        self.price.insert(0, values[3])

        self.status.delete(0, tk.END)
        self.status.insert(0, values[4])

    # ------------------------------------------------------------
    def add(self):
        if not self.room_no.get():
            messagebox.showwarning("Warning", "Please enter room number!")
            return

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Rooms(RoomNumber, RoomType, Price, Status)
            VALUES (?, ?, ?, ?)
        """, (self.room_no.get(), self.type.get(), self.price.get(), self.status.get()))
        conn.commit()

        self.load()
        self.clear_form()
        messagebox.showinfo("Success", "Room added!")

    # ------------------------------------------------------------
    def update(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "Select a room to update!")
            return

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE Rooms SET RoomNumber=?, RoomType=?, Price=?, Status=?
            WHERE RoomID=?
        """, (self.room_no.get(), self.type.get(), self.price.get(), self.status.get(), self.selected_id))
        conn.commit()

        self.load()
        self.clear_form()
        messagebox.showinfo("Success", "Room updated!")

    # ------------------------------------------------------------
    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "Select a room to delete!")
            return

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Rooms WHERE RoomID=?", (self.selected_id,))
        conn.commit()

        self.load()
        self.clear_form()
        messagebox.showinfo("Deleted", "Room removed!")

    # ------------------------------------------------------------
    def clear_form(self):
        self.room_no.delete(0, tk.END)
        self.price.delete(0, tk.END)
        self.status.delete(0, tk.END)
        self.type.set("")
        self.selected_id = None


# Example run
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    RoomWindow(root)
    root.mainloop()
