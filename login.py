import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox
from db import get_connection
from main import HotelDashboard

class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("SunRise Hotel - Login")
        self.root.geometry("1280x720")

        # Background
        bg_img = Image.open("back.jpg").resize((1280, 720))
        self.bg_photo = ImageTk.PhotoImage(bg_img)

        bg_label = tk.Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        

        # ---------------------------
        #   LOGIN WIDGET POSITIONS
        # ---------------------------
        center_x = 640
        start_y = 250


        # Username Label
        tk.Label(self.root, text="Username", fg="black",
                 font=("Arial", 11, "bold"), bg="white").place(x=center_x - 20, y=start_y)

        # Username Entry
        self.username = tk.Entry(self.root, font=("Arial", 11), width=30)
        self.username.place(x=center_x - 100, y=start_y + 30)

        # Password Label
        tk.Label(self.root, text="Password", fg="black",
                 font=("Arial", 11, "bold"), bg="white").place(x=center_x - 20, y=start_y + 80)

        # Password Entry
        self.password = tk.Entry(self.root, show="*", font=("Arial", 11), width=30)
        self.password.place(x=center_x - 100, y=start_y + 110)

        # Eye Button (aligned inside password entry)
        eye_img = Image.open("hide.png").resize((20, 20))
        self.eye_photo = ImageTk.PhotoImage(eye_img)

        self.show_password = False
        self.eye_button = tk.Button(
            self.root,
            image=self.eye_photo,
            bd=0,
            bg="white",
            activebackground="white",
            command=self.toggle_password
        )
        self.eye_button.place(x=center_x + 155, y=start_y + 108)  # aligned inside entry at right

        # Login Button
        tk.Button(
            self.root,
            text="Login",
            font=("Arial", 12, "bold"),
            bg= "#3A4247",
            fg="white",
            width=20,
            relief="flat",
            command=self.login
        ).place(x=center_x - 80, y=start_y + 170)

        self.root.mainloop()

    # Toggle password
    def toggle_password(self):
        if self.show_password:
            self.password.config(show="*")
        else:
            self.password.config(show="")
        self.show_password = not self.show_password

    # LOGIN FUNCTION
    def login(self):
        user = self.username.get()
        pwd = self.password.get()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Users WHERE Username=? AND Password=?", (user, pwd))
        row = cursor.fetchone()

        if row:
            self.root.destroy()
            dashboard_root = tk.Tk()
            HotelDashboard(dashboard_root)
            dashboard_root.mainloop()
        else:
            messagebox.showerror("Error", "Invalid Login")


if __name__ == "__main__":
    LoginWindow()
