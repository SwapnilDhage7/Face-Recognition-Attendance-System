from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from time import strftime
from datetime import datetime
import cv2
import mysql.connector
from PIL import Image, ImageTk
import os
import csv
from tkinter import filedialog
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime, timedelta
import random
import threading
#from time_slot import TimeSlotManager   




def send_otp_sms(to_number: str, otp: str, student_name: str) -> bool:
    """Send OTP SMS when student is marked Present. Returns True on success."""
    try:
        from twilio.rest import Client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=(
                f"Attendance System: Hello {student_name}, your attendance has been "
                f"marked as PRESENT. Your OTP verification code is: {otp}. Valid for 5 minutes."
            ),
            from_=TWILIO_FROM_NUMBER,
            to=to_number
        )
        print(f"[OTP SMS] Sent to {to_number} | SID: {message.sid}")
        return True
    except ImportError:
        print("[OTP SMS] Twilio not installed. Run: pip install twilio")
        return False
    except Exception as e:
        print(f"[OTP SMS] Failed: {e}")
        return False


def send_absent_sms(to_number: str, student_name: str, date: str, time: str) -> bool:
    """Send absence alert SMS to registered phone number. Returns True on success."""
    try:
        from twilio.rest import Client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=(
                f"Attendance Alert: Dear Parent/Guardian, this is to inform you that "
                f"your ward {student_name} was marked ABSENT on {date} at {time}. "
                f"Please contact the institution for more details."
            ),
            from_=TWILIO_FROM_NUMBER,
            to=to_number
        )
        print(f"[Absent SMS] Sent to {to_number} | SID: {message.sid}")
        return True
    except ImportError:
        print("[Absent SMS] Twilio not installed. Run: pip install twilio")
        return False
    except Exception as e:
        print(f"[Absent SMS] Failed: {e}")
        return False


mydata = []

class Employee_Attendance:
    def __init__(self, root):
        self.root = root
        self.root.title("Student_Attendance")
        self.root.geometry("1530x790+0+0")

        try:
            self.root.wm_iconbitmap(r"F:\Hackthon\Face Recognition\face_recog1.ico")
        except:
            pass

        # ── Variables ──────────────────────────────────────────────────────
        self.var_atten_id     = StringVar()
        self.var_atten_name   = StringVar()
        self.var_atten_time   = StringVar()
        self.var_atten_date   = StringVar()
        self.var_atten_status = StringVar()
        self.var_phone        = StringVar()   # e.g. +91XXXXXXXXXX
        self._pending_otps    = {}            # {student_id: otp_string}

        self.setup_images()

        title_lb = Label(self.root, text="Attendance Management System",
                         font=("Algerian", 30, "bold"), bg="darkblue", fg="white")
        title_lb.place(x=0, y=0, width=1530, height=55)

        self.setup_main_frame()
        self.setup_left_frame()
        self.setup_right_frame()
        self.sample_data()

    # ── Image helpers ──────────────────────────────────────────────────────
    def setup_images(self):
        image_paths = {
            'top1': r"F:\Hackthon\Face Recognition\photos\attendance.jpg",
            'top2': r"F:\Hackthon\Face Recognition\photos\attendance2.jpg",
            'top3': r"F:\Hackthon\Face Recognition\photos\attendance1.jpg",
            'bg':   r"F:\Hackthon\Face Recognition\photos\Face7.jpg",
            'left': r"F:\Hackthon\Face Recognition\photos\attendance2.jpg"
        }
        self.photoimg_top1 = self.load_image(image_paths['top1'], (550, 130))
        self.photoimg_top2 = self.load_image(image_paths['top2'], (550, 130))
        self.photoimg_top3 = self.load_image(image_paths['top3'], (550, 130))
        self.photoimg_bg   = self.load_image(image_paths['bg'],   (1530, 710))
        self.photoimg_left = self.load_image(image_paths['left'], (720, 140))

    def load_image(self, path, size):
        try:
            img = Image.open(path)
            img = img.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(img)
        except:
            img = Image.new('RGB', size, color='lightgray')
            return ImageTk.PhotoImage(img)

    # ── Frame builders ─────────────────────────────────────────────────────
    def setup_main_frame(self):
        bg_img = Label(self.root, image=self.photoimg_bg)
        bg_img.place(x=0, y=55, width=1530, height=735)
        main_frame = Frame(bg_img, bd=3, bg="light blue")
        main_frame.place(x=0, y=50, width=1530, height=650)

    def setup_left_frame(self):
        Left_frame = LabelFrame(self.root, bd=3, bg="light blue", relief=RIDGE,
                                text="Student Attendance Detail",
                                font=("Times New Roman", 15, "bold"))
        Left_frame.place(x=10, y=70, width=740, height=580)

        f_lb_1 = Label(Left_frame, image=self.photoimg_left)
        f_lb_1.place(x=5, y=0, width=720, height=140)

        left_inside_frame = Frame(Left_frame, bd=3, relief=RIDGE, bg="light blue")
        left_inside_frame.place(x=5, y=150, width=725, height=400)

        self.create_entry_fields(left_inside_frame)

        btn_frame = Frame(left_inside_frame, bd=3, bg="white", relief=RIDGE)
        btn_frame.place(x=0, y=320, width=700, height=35)

        Button(btn_frame, text="Import CSV",    command=self.importCSV,          width=15,
               font=("times new roman", 12, "bold"), bg="blue",      fg="white").grid(row=0, column=0, padx=2)
        Button(btn_frame, text="Export CSV",    command=self.exportCSV,          width=15,
               font=("times new roman", 12, "bold"), bg="blue",      fg="white").grid(row=0, column=1, padx=2)
        Button(btn_frame, text="Weekly Report", command=self.exportWeeklyReport, width=15,
               font=("times new roman", 12, "bold"), bg="darkgreen", fg="white").grid(row=0, column=2, padx=2)
        Button(btn_frame, text="Add Data",      command=self.add_data,           width=15,
               font=("times new roman", 12, "bold"), bg="green",     fg="white").grid(row=0, column=3, padx=2)
        Button(btn_frame, text="Reset",         command=self.resetData,          width=15,
               font=("times new roman", 12, "bold"), bg="blue",      fg="white").grid(row=0, column=4, padx=2)

    def create_entry_fields(self, frame):
        fields = [
            ("Student_ID :",   self.var_atten_id),
            ("Student_Name :", self.var_atten_name),
            ("Time :",         self.var_atten_time),
            ("Date :",         self.var_atten_date),
            ("Phone No. :",    self.var_phone),      # e.g. +91XXXXXXXXXX
        ]
        for i, (label, var) in enumerate(fields):
            Label(frame, text=label, font=("Times New Roman", 15, "bold"),
                  bg="light blue", fg="black").grid(row=i, column=0, padx=10, pady=8, sticky="W")
            ttk.Entry(frame, textvariable=var, width=20,
                      font=("times new roman", 13, "bold")).grid(row=i, column=1, padx=10, pady=8, sticky="W")

        Label(frame, text="Attendance status:", font=("Times New Roman", 15, "bold"),
              bg="light blue", fg="black").grid(row=5, column=0, padx=10, pady=5, sticky="W")

        self.atten_status = ttk.Combobox(frame, textvariable=self.var_atten_status,
                                         state="readonly", font=("Times New Roman", 13, "bold"), width=20)
        self.atten_status["values"] = ("Status", "Present", "Absent")
        self.atten_status.current(0)
        self.atten_status.grid(row=5, column=1, padx=10, pady=8, sticky="W")

    def setup_right_frame(self):
        Right_frame = LabelFrame(self.root, bd=3, bg="light blue", relief=RIDGE,
                                 text="Attendance Detail", font=("Times New Roman", 15, "bold"))
        Right_frame.place(x=770, y=70, width=740, height=580)

        table_frame = Frame(Right_frame, bd=3, bg="white", relief=RIDGE)
        table_frame.place(x=5, y=5, width=720, height=470)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.AttendanceReportTable = ttk.Treeview(
            table_frame,
            columns=("ID", "Name", "Time", "Date", "Attendance Status"),
            xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT,  fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.configure_table()
        self.AttendanceReportTable.pack(fill=BOTH, expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease-1>", self.get_cursor)

    def configure_table(self):
        self.AttendanceReportTable["show"] = "headings"
        headings = {"ID": "Student_ID", "Name": "Name", "Time": "Time",
                    "Date": "Date", "Attendance Status": "Attendance Status"}
        for col, heading in headings.items():
            self.AttendanceReportTable.heading(col, text=heading)
            self.AttendanceReportTable.column(col, width=130)

    # ── Data helpers ───────────────────────────────────────────────────────
    def sample_data(self):
        sample_rows = [
            ("STD001", "Swapnil Dhage", "09:30 AM", "2024-01-15", "Present"),
            ("STD002", "Om Pawar",      "09:45 AM", "2024-01-15", "Present"),
            ("STD003", "Taher Tamboli", "10:00 AM", "2024-01-15", "Absent"),
        ]
        global mydata
        mydata = sample_rows[:]
        self.fetchData(mydata)

    def fetchData(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("", "end", values=i)

    def get_cursor(self, event=None):
        cursor_row = self.AttendanceReportTable.focus()
        if cursor_row:
            rows = self.AttendanceReportTable.item(cursor_row)["values"]
            self.var_atten_id.set(rows[0])
            self.var_atten_name.set(rows[1])
            self.var_atten_time.set(rows[2])
            self.var_atten_date.set(rows[3])
            self.var_atten_status.set(rows[4])
            self.var_phone.set(rows[5] if len(rows) > 5 else "")

    def resetData(self):
        self.var_atten_id.set("")
        self.var_atten_name.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_status.set("Status")
        self.var_phone.set("")

    def _save_row(self, new_row):
        """Commit a validated row to mydata and refresh the table."""
        global mydata
        mydata.append(new_row)
        self.fetchData(mydata)
        self.resetData()
        messagebox.showinfo("Success", "Attendance data added successfully!", parent=self.root)

    # ── Core: Add Data ─────────────────────────────────────────────────────
    def add_data(self):
        """
        Present → OTP generated, sent via SMS, verified before saving.
        Absent  → Record saved immediately + absence alert SMS sent.
        """
        if self.var_atten_status.get() == "Status":
            messagebox.showwarning("Warning", "Please select attendance status!", parent=self.root)
            return

        new_row = [
            self.var_atten_id.get(),
            self.var_atten_name.get(),
            self.var_atten_time.get(),
            self.var_atten_date.get(),
            self.var_atten_status.get(),
        ]

        if not all(data for data in new_row[:4]):
            messagebox.showwarning("Warning", "Please fill all required fields!", parent=self.root)
            return

        phone        = self.var_phone.get().strip()
        student_name = self.var_atten_name.get()
        student_id   = self.var_atten_id.get()
        date         = self.var_atten_date.get()
        time         = self.var_atten_time.get()
        status       = self.var_atten_status.get()

        # Phone required for both SMS types
        if not phone:
            messagebox.showwarning(
                "Phone Required",
                "Please enter the registered phone number.\n"
                "• Present → OTP verification SMS\n"
                "• Absent  → Absence alert SMS",
                parent=self.root
            )
            return

        # ══════════════════════════════════════════════════════════════════
        #  PRESENT: send OTP → verify → save
        # ══════════════════════════════════════════════════════════════════
        if status == "Present":
            otp = str(random.randint(100000, 999999))
            self._pending_otps[student_id] = otp

            def _send_otp():
                success = send_otp_sms(phone, otp, student_name)
                if success:
                    self.root.after(0, lambda: messagebox.showinfo(
                        "OTP Sent",
                        f"OTP sent to {phone}.\nAsk the student to verify.",
                        parent=self.root
                    ))
                else:
                    self.root.after(0, lambda: messagebox.showinfo(
                        "OTP (Test Mode)",
                        f"[Twilio not configured]\nOTP for {student_name}: {otp}",
                        parent=self.root
                    ))

            threading.Thread(target=_send_otp, daemon=True).start()
            self._verify_otp_dialog(student_id, student_name, phone, new_row)

        # ══════════════════════════════════════════════════════════════════
        #  ABSENT: save immediately + send absence alert SMS
        # ══════════════════════════════════════════════════════════════════
        elif status == "Absent":
            # 1. Save the attendance record right away
            self._save_row(new_row)

            # 2. Send absence notification SMS in background
            def _send_absent():
                success = send_absent_sms(phone, student_name, date, time)
                if success:
                    self.root.after(0, lambda: messagebox.showinfo(
                        "Absent Alert Sent ✅",
                        f"Absence notification SMS sent to:\n{phone}\n\nStudent: {student_name}",
                        parent=self.root
                    ))
                else:
                    # Show what the SMS would say (test/demo mode)
                    preview = (
                        f"Attendance Alert: Dear Parent/Guardian, your ward "
                        f"{student_name} was marked ABSENT on {date} at {time}. "
                        f"Please contact the institution for more details."
                    )
                    self.root.after(0, lambda: messagebox.showinfo(
                        "Absent SMS (Test Mode)",
                        f"[Twilio not configured]\n\n"
                        f"SMS that would be sent to {phone}:\n\n"
                        f"\"{preview}\"",
                        parent=self.root
                    ))

            threading.Thread(target=_send_absent, daemon=True).start()

    # ── OTP Verification dialog (Present only) ─────────────────────────────
    def _verify_otp_dialog(self, student_id, student_name, phone, new_row):
        """Modal dialog: verify OTP before saving Present attendance."""
        dialog = Toplevel(self.root)
        dialog.title("OTP Verification")
        dialog.geometry("400x250+550+280")
        dialog.resizable(False, False)
        dialog.grab_set()

        Label(dialog, text="Enter OTP sent to registered number",
              font=("Times New Roman", 13, "bold"), pady=10).pack()
        Label(dialog, text=f"Student : {student_name}",
              font=("Times New Roman", 11)).pack()
        Label(dialog, text=f"Phone   : {phone}",
              font=("Times New Roman", 10), fg="gray").pack()

        otp_var = StringVar()
        ttk.Entry(dialog, textvariable=otp_var, font=("Times New Roman", 16, "bold"),
                  width=10, justify="center").pack(pady=10)

        status_lbl = Label(dialog, text="", font=("Times New Roman", 11, "bold"))
        status_lbl.pack()

        def verify():
            entered  = otp_var.get().strip()
            expected = self._pending_otps.get(student_id, "")
            if entered == expected:
                del self._pending_otps[student_id]
                dialog.destroy()
                self._save_row(new_row)
                messagebox.showinfo("Verified",
                                    "OTP verified! Attendance marked as Present.",
                                    parent=self.root)
            else:
                status_lbl.config(text="❌ Incorrect OTP. Try again.", fg="red")

        def resend():
            new_otp = str(random.randint(100000, 999999))
            self._pending_otps[student_id] = new_otp
            threading.Thread(
                target=lambda: send_otp_sms(phone, new_otp, student_name),
                daemon=True
            ).start()
            status_lbl.config(text="✅ OTP resent!", fg="green")

        btn_frame = Frame(dialog)
        btn_frame.pack(pady=6)
        Button(btn_frame, text="Verify",     command=verify,         bg="green",      fg="white",
               font=("Times New Roman", 12, "bold"), width=10).grid(row=0, column=0, padx=6)
        Button(btn_frame, text="Resend OTP", command=resend,         bg="darkorange", fg="white",
               font=("Times New Roman", 12, "bold"), width=12).grid(row=0, column=1, padx=6)
        Button(btn_frame, text="Cancel",     command=dialog.destroy, bg="red",        fg="white",
               font=("Times New Roman", 12, "bold"), width=10).grid(row=0, column=2, padx=6)

    # ── CSV / Excel ────────────────────────────────────────────────────────
    def importCSV(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(
            initialdir=os.getcwd(), title="Open CSV",
            filetypes=(("CSV files", "*.csv"), ('All files', "*.*")),
            parent=self.root
        )
        if fln:
            try:
                with open(fln, 'r', encoding='utf-8') as csvfile:
                    readCSV = csv.reader(csvfile, delimiter=',')
                    next(readCSV)
                    for row_num, row in enumerate(readCSV, 2):
                        if len(row) >= 5:
                            mydata.append([str(c).strip() for c in row[:5]])
                        else:
                            print(f"Skipping row {row_num}: insufficient columns")
                self.fetchData(mydata)
                messagebox.showinfo("Success", f"Imported {len(mydata)} records successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to import CSV: {str(e)}")

    def exportCSV(self):
        global mydata
        if not mydata:
            messagebox.showerror("No Data", "No data found to export!", parent=self.root)
            return
        fln = filedialog.asksaveasfilename(
            initialdir=os.getcwd(), title="Save CSV As",
            defaultextension=".csv",
            filetypes=(("CSV files", "*.csv"), ('All files', "*.*")),
            parent=self.root
        )
        if fln:
            try:
                with open(fln, mode="w", newline="", encoding='utf-8') as csvfile:
                    w = csv.writer(csvfile)
                    w.writerow(["Student_ID", "Name", "Time", "Date", "Status"])
                    w.writerows(mydata)
                messagebox.showinfo("Success",
                                    f"Data exported to {os.path.basename(fln)} successfully!",
                                    parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", str(e), parent=self.root)

    def exportWeeklyReport(self):
        global mydata
        if not mydata:
            messagebox.showerror("No Data", "No data found to export!", parent=self.root)
            return

        fln = filedialog.asksaveasfilename(
            initialdir=os.getcwd(), title="Save Weekly Report As",
            defaultextension=".xlsx",
            filetypes=(("Excel files", "*.xlsx"), ('All files', "*.*")),
            parent=self.root
        )
        if not fln:
            return

        try:
            weeks    = {}
            unparsed = []
            for row in mydata:
                sid, name, time_, date_, status = (str(c).strip() for c in row[:5])
                parsed = None
                for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d"):
                    try:
                        parsed = datetime.strptime(date_, fmt); break
                    except ValueError:
                        continue
                if parsed:
                    year, week, _ = parsed.isocalendar()
                    weeks.setdefault((year, week), []).append((sid, name, time_, date_, status, parsed))
                else:
                    unparsed.append((sid, name, time_, date_, status))

            hdr_font   = Font(name="Arial", bold=True, color="FFFFFF", size=11)
            hdr_fill   = PatternFill("solid", start_color="1F3864")
            week_fill  = PatternFill("solid", start_color="2E75B6")
            alt_fill   = PatternFill("solid", start_color="DEEAF1")
            sum_fill   = PatternFill("solid", start_color="E2EFDA")
            sum_font   = Font(name="Arial", bold=True, size=10)
            data_font  = Font(name="Arial", size=10)
            center     = Alignment(horizontal="center", vertical="center", wrap_text=True)
            left_align = Alignment(horizontal="left",   vertical="center")
            thin   = Side(style="thin", color="B0B0B0")
            border = Border(left=thin, right=thin, top=thin, bottom=thin)

            COLS       = ["Student ID", "Student Name", "Time", "Date", "Attendance Status"]
            COL_WIDTHS = [14, 22, 12, 14, 20]

            wb     = Workbook()
            ws_sum = wb.active
            ws_sum.title = "Weekly Summary"
            ws_sum.sheet_view.showGridLines = False

            ws_sum.merge_cells("A1:F1")
            c_title = ws_sum.cell(row=1, column=1, value="Attendance Weekly Summary Report")
            c_title.font = Font(name="Arial", bold=True, size=14, color="FFFFFF")
            c_title.fill = PatternFill("solid", start_color="1F3864")
            c_title.alignment = center

            ws_sum.merge_cells("A2:F2")
            c_sub = ws_sum.cell(row=2, column=1,
                                value=f"Generated on: {datetime.now().strftime('%d %b %Y  %I:%M %p')}")
            c_sub.font = Font(name="Arial", italic=True, size=10, color="595959")
            c_sub.alignment = center

            for col, h in enumerate(["Week No.", "Week Range", "Total Students",
                                      "Present", "Absent", "Attendance %"], 1):
                c = ws_sum.cell(row=4, column=col, value=h)
                c.font = hdr_font; c.fill = hdr_fill; c.alignment = center; c.border = border

            for i, w in enumerate([12, 26, 16, 12, 12, 16], 1):
                ws_sum.column_dimensions[get_column_letter(i)].width = w

            sum_row = 5

            for (year, week_num) in sorted(weeks.keys()):
                records    = sorted(weeks[(year, week_num)], key=lambda x: x[5])
                jan4       = datetime(year, 1, 4)
                week_start = jan4 - timedelta(days=jan4.weekday()) + timedelta(weeks=week_num - 1)
                week_end   = week_start + timedelta(days=6)
                week_label = (f"Week {week_num:02d}  "
                              f"({week_start.strftime('%d %b')} – {week_end.strftime('%d %b %Y')})")
                ws = wb.create_sheet(title=f"Week_{year}_W{week_num:02d}")
                ws.sheet_view.showGridLines = False

                ws.merge_cells(f"A1:{get_column_letter(len(COLS))}1")
                c_wk = ws.cell(row=1, column=1, value=f"Attendance Report  |  {week_label}")
                c_wk.font = Font(name="Arial", bold=True, size=13, color="FFFFFF")
                c_wk.fill = week_fill; c_wk.alignment = center
                ws.row_dimensions[1].height = 28

                for col, (h, w) in enumerate(zip(COLS, COL_WIDTHS), 1):
                    c = ws.cell(row=2, column=col, value=h)
                    c.font = hdr_font; c.fill = hdr_fill; c.alignment = center; c.border = border
                    ws.column_dimensions[get_column_letter(col)].width = w

                present = absent = 0
                for r_idx, (sid, name, time_, date_, status, _) in enumerate(records, 3):
                    row_fill = alt_fill if r_idx % 2 == 0 else None
                    for col, val in enumerate([sid, name, time_, date_, status], 1):
                        c = ws.cell(row=r_idx, column=col, value=val)
                        c.font = data_font
                        c.alignment = center if col != 2 else left_align
                        c.border = border
                        if row_fill: c.fill = row_fill
                    if status.lower() == "present": present += 1
                    else: absent += 1

                total         = present + absent
                last_data_row = 2 + len(records)
                sum_r         = last_data_row + 2

                for col, lbl in enumerate(["Week Summary", "Total", "Present", "Absent", "Attendance %"], 1):
                    lc = ws.cell(row=sum_r - 1, column=col,
                                 value="Week Summary" if col == 1 else lbl)
                    lc.font = Font(name="Arial", bold=True, color="FFFFFF", size=10)
                    lc.fill = hdr_fill; lc.alignment = center; lc.border = border

                for col, val in enumerate(["", total, present, absent,
                                            f"=D{sum_r}/C{sum_r}" if total else 0], 1):
                    vc = ws.cell(row=sum_r, column=col, value=val)
                    vc.font = sum_font; vc.fill = sum_fill
                    vc.alignment = center; vc.border = border

                week_range_str = f"{week_start.strftime('%d %b')} – {week_end.strftime('%d %b %Y')}"
                pct_formula    = f"=D{sum_row}/C{sum_row}" if total else 0
                for col, val in enumerate([f"Week {week_num:02d}", week_range_str,
                                            total, present, absent, pct_formula], 1):
                    c = ws_sum.cell(row=sum_row, column=col, value=val)
                    c.font = data_font; c.alignment = center; c.border = border
                    if col == 6: c.number_format = "0.0%"
                    if sum_row % 2 == 0: c.fill = alt_fill
                sum_row += 1

            if unparsed:
                ws_u = wb.create_sheet("Undated Records")
                ws_u.cell(row=1, column=1,
                          value="Records with unrecognised date format").font = Font(bold=True, color="FF0000")
                for col, h in enumerate(COLS, 1):
                    c = ws_u.cell(row=2, column=col, value=h)
                    c.font = hdr_font; c.fill = hdr_fill; c.alignment = center
                for r, row in enumerate(unparsed, 3):
                    for col, val in enumerate(row, 1):
                        ws_u.cell(row=r, column=col, value=val).font = data_font

            wb.save(fln)
            messagebox.showinfo(
                "Success",
                f"Weekly report saved!\n\n"
                f"• {len(mydata)} records exported\n"
                f"• {len(weeks)} week sheet(s) created\n"
                f"• File: {os.path.basename(fln)}",
                parent=self.root
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export weekly report:\n{str(e)}", parent=self.root)


if __name__ == '__main__':
    root = Tk()
    obj = Employee_Attendance(root)
    root.mainloop()
