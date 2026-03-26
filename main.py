from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
from time import strftime
from datetime import datetime
import tkinter
from emp_detail import Employee_Detail
from train import Train_Dataset
from face_recognition import Face_Recognition
from attendance import Employee_Attendance
from developer import Developer
from help import Help
from time_slot import TimeSlotManager          


class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition Attendance System")
        self.root.geometry("1530x790+0+0")
        self.root.configure(bg="#0a0a0f")
        self.root.wm_iconbitmap(r"F:\Hackthon\Face Recognition\face_recog1.ico")

        # ── Color Palette ──────────────────────────────────────────
        BG        = "#0a0a0f"
        PANEL     = "#10101a"
        CARD      = "#14141f"
        BORDER    = "#1e1e30"
        ACCENT    = "#00e5ff"
        ACCENT2   = "#7c4dff"
        TEXT      = "#e0e0f0"
        MUTED     = "#5a5a7a"

        # ── Canvas for scanline / grid background ──────────────────
        self.canvas = Canvas(self.root, bg=BG, highlightthickness=0)
        self.canvas.place(x=0, y=0, width=1530, height=790)

        for x in range(0, 1530, 40):
            for y in range(0, 790, 40):
                self.canvas.create_oval(x, y, x+2, y+2, fill="#1a1a2a", outline="")

        self.canvas.create_rectangle(0, 0, 1530, 3, fill=ACCENT, outline="")
        self.canvas.create_rectangle(0, 3, 1530, 5, fill=ACCENT2, outline="")

        # ── Header bar ─────────────────────────────────────────────
        header = Frame(self.root, bg=PANEL, height=80)
        header.place(x=0, y=5, width=1530, height=80)
        Frame(header, bg=ACCENT, width=4).place(x=0, y=0, width=4, height=80)

        title_frame = Frame(header, bg=PANEL)
        title_frame.place(x=20, y=0, width=900, height=80)

        Label(title_frame,
              text="◈  FACE RECOGNITION ATTENDANCE SYSTEM",
              font=("Courier New", 22, "bold"),
              bg=PANEL, fg=ACCENT).place(x=10, y=15)

        Label(title_frame,
              text="Biometric · AI-Powered · Real-Time",
              font=("Courier New", 10),
              bg=PANEL, fg=MUTED).place(x=14, y=50)

        # ── Live clock ─────────────────────────────────────────────
        self.clock_var = StringVar()
        self.date_var  = StringVar()

        clock_frame = Frame(header, bg=PANEL)
        clock_frame.place(x=1200, y=10, width=310, height=60)

        Label(clock_frame, textvariable=self.clock_var,
              font=("Courier New", 26, "bold"),
              bg=PANEL, fg=ACCENT).pack(anchor="e")

        Label(clock_frame, textvariable=self.date_var,
              font=("Courier New", 11),
              bg=PANEL, fg=MUTED).pack(anchor="e")

        self._tick()

        Frame(self.root, bg=BORDER, height=1).place(x=0, y=85, width=1530, height=1)

        # ── Status bar strip ───────────────────────────────────────
        status = Frame(self.root, bg="#0d0d18", height=28)
        status.place(x=0, y=86, width=1530, height=28)

        Label(status, text="● SYSTEM ONLINE", font=("Courier New", 9, "bold"),
              bg="#0d0d18", fg="#00ff88").place(x=18, y=6)
        Label(status, text="●  DATABASE CONNECTED", font=("Courier New", 9),
              bg="#0d0d18", fg=MUTED).place(x=160, y=6)
        Label(status, text="●  CAMERA READY", font=("Courier New", 9),
              bg="#0d0d18", fg=MUTED).place(x=360, y=6)

        # ── Main content area ──────────────────────────────────────
        content = Frame(self.root, bg=BG)
        content.place(x=0, y=114, width=1530, height=676)

        Label(content, text="MODULES", font=("Courier New", 11, "bold"),
              bg=BG, fg=MUTED).place(x=40, y=14)
        Frame(content, bg=BORDER, height=1).place(x=40, y=34, width=1450, height=1)

        # ── Button definitions  (9 modules now) ───────────────────
        modules = [
            ("Student Details",  "Manage Records",    self.emp_details,       "👤", 0, 0),
            ("Face Detector",    "Capture & Detect",  self.face_data,         "🎯", 0, 1),
            ("Attendance",       "View & Export",     self.attendance_data,   "📋", 0, 2),
            ("Time Slots",       "Set Time Windows",  self.time_slot_data,    "⏱", 0, 3),  # ← NEW
            ("Train Face",       "ML Model Train",    self.train_data,        "🧠", 1, 0),
            ("Photos",           "Image Gallery",     self.open_img,          "🖼", 1, 1),
            ("Help",             "Documentation",     self.help,              "❓", 1, 2),
            ("Developer",        "About & Credits",   self.developer_data,    "💻", 1, 3),
            ("Exit",             "Close Application", self.iExit,             "⏻", 2, 0),
        ]

        CARD_W, CARD_H = 300, 240
        START_X = 80
        START_Y = 40
        GAP_X   = 340
        GAP_Y   = 270

        self.card_refs = []

        for label, sub, cmd, icon, row, col in modules:
            cx = START_X + col * GAP_X
            cy = START_Y + row * GAP_Y

            is_exit     = (label == "Exit")
            is_timeslot = (label == "Time Slots")
            card_bg    = "#1a0a0a"  if is_exit     else ("#0a0f1a" if is_timeslot else CARD)
            border_col = "#ff4444"  if is_exit     else (ACCENT2   if is_timeslot else BORDER)
            accent_col = "#ff4444"  if is_exit     else (ACCENT2   if is_timeslot else ACCENT)
            icon_bg    = "#2a0a0a"  if is_exit     else ("#0d0a2a" if is_timeslot else "#0d1a2a")

            card = Frame(content, bg=card_bg,
                         highlightbackground=border_col,
                         highlightthickness=1)
            card.place(x=cx, y=cy, width=CARD_W, height=CARD_H)

            Frame(card, bg=accent_col, height=2).place(x=0, y=0, width=CARD_W, height=2)

            icon_lbl = Label(card, text=icon, font=("Segoe UI Emoji", 36),
                             bg=icon_bg, fg=accent_col, width=3)
            icon_lbl.place(x=(CARD_W-80)//2, y=30, width=80, height=80)

            Label(card, text=label,
                  font=("Courier New", 14, "bold"),
                  bg=card_bg, fg=TEXT).place(x=0, y=122, width=CARD_W)

            Label(card, text=sub,
                  font=("Courier New", 9),
                  bg=card_bg, fg=MUTED).place(x=0, y=148, width=CARD_W)

            btn = Button(card,
                         text="LAUNCH  ▶",
                         font=("Courier New", 10, "bold"),
                         bg=accent_col, fg="#000000",
                         activebackground="#ffffff", activeforeground="#000000",
                         relief="flat", cursor="hand2", command=cmd, bd=0)
            btn.place(x=40, y=185, width=CARD_W - 80, height=34)

            def _enter(e, f=card, ac=accent_col, bg=card_bg):
                f.config(highlightbackground=ac, highlightthickness=2)

            def _leave(e, f=card, bc=border_col):
                f.config(highlightbackground=bc, highlightthickness=1)

            card.bind("<Enter>", _enter)
            card.bind("<Leave>", _leave)
            for child in card.winfo_children():
                child.bind("<Enter>", _enter)
                child.bind("<Leave>", _leave)

            self.card_refs.append((card, btn))

        # ── Footer ─────────────────────────────────────────────────
        footer = Frame(self.root, bg=PANEL, height=20)
        footer.place(x=0, y=770, width=1530, height=20)
        Frame(footer, bg=ACCENT2, height=2).place(x=0, y=0, width=1530, height=2)
        Label(footer, text="© Face Recognition Attendance System  |  v2.0",
              font=("Courier New", 8), bg=PANEL, fg=MUTED).place(x=20, y=3)

    # ── Clock updater ───────────────────────────────────────────────
    def _tick(self):
        self.clock_var.set(strftime("%H:%M:%S"))
        self.date_var.set(datetime.now().strftime("%A, %d %B %Y"))
        self.root.after(1000, self._tick)

    # ── Module launchers ───────────────────────────────────────────
    def open_img(self):
        os.startfile(r"F:\Hackthon\Face Recognition\Data")

    def iExit(self):
        self.iExit = tkinter.messagebox.askyesno(
            "Exit", "Do you want to exit?", parent=self.root)
        if self.iExit > 0:
            self.root.destroy()

    def emp_details(self):
        self.new_window = Toplevel(self.root)
        self.new_window.title("Employee Details")
        self.app = Employee_Detail(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.new_window.title("Train Data")
        self.app = Train_Dataset(self.new_window)

    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.new_window.title("Face recognition")
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.new_window.title("Attendance Data")
        self.app = Employee_Attendance(self.new_window)

    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.new_window.title("Developer Data")
        self.app = Developer(self.new_window)

    def help(self):
        self.new_window = Toplevel(self.root)
        self.new_window.title("Help")
        self.app = Help(self.new_window)

    def time_slot_data(self):                        # ← NEW
        self.new_window = Toplevel(self.root)
        self.new_window.title("Time Slot Manager")
        self.app = TimeSlotManager(self.new_window)


if __name__ == '__main__':
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
