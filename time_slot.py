import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import json
import os

# ── Color Palette (matches main.py) ──────────────────────────────
BG        = "#0a0a0f"
PANEL     = "#10101a"
CARD      = "#14141f"
BORDER    = "#1e1e30"
ACCENT    = "#00e5ff"
ACCENT2   = "#7c4dff"
TEXT      = "#e0e0f0"
MUTED     = "#5a5a7a"
SUCCESS   = "#00ff88"
WARNING   = "#ffaa00"
DANGER    = "#ff4444"
FONT_MONO = "Courier New"


class TimeSlotManager:
    """
    Standalone Time Slot Module for Face Recognition Attendance System.
    Allows admin / user to define, edit and select attendance time slots
    (e.g. Morning Shift, Evening Shift, custom windows).
    The chosen slot is persisted to 'time_slots.json' and can be read
    by the main attendance module.
    """

    SLOT_FILE = "time_slots.json"

    # Pre-defined default slots
    DEFAULT_SLOTS = [
        {"name": "Morning Shift",   "start": "06:00", "end": "09:00", "color": SUCCESS},
        {"name": "First Half",      "start": "09:00", "end": "13:00", "color": ACCENT},
        {"name": "Lunch Break",     "start": "13:00", "end": "14:00", "color": WARNING},
        {"name": "Second Half",     "start": "14:00", "end": "18:00", "color": ACCENT2},
        {"name": "Evening Shift",   "start": "18:00", "end": "21:00", "color": "#ff6b35"},
        {"name": "Night Shift",     "start": "21:00", "end": "06:00", "color": "#9b59b6"},
    ]

    def __init__(self, root):
        self.root = root
        self.root.title("Time Slot Manager — Attendance System")
        self.root.geometry("1100x720+100+50")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.slots = self._load_slots()
        self.active_slot_idx = tk.IntVar(value=-1)
        self.selected_row    = None   # index of slot being edited

        self._build_ui()
        self._refresh_slot_list()
        self._tick()

    # ── Persistence ───────────────────────────────────────────────
    def _load_slots(self):
        if os.path.exists(self.SLOT_FILE):
            try:
                with open(self.SLOT_FILE, "r") as f:
                    data = json.load(f)
                return data.get("slots", list(self.DEFAULT_SLOTS))
            except Exception:
                pass
        return list(self.DEFAULT_SLOTS)

    def _save_slots(self):
        active = self.active_slot_idx.get()
        payload = {
            "slots":         self.slots,
            "active_index":  active,
            "active_slot":   self.slots[active] if 0 <= active < len(self.slots) else None,
            "saved_at":      datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        with open(self.SLOT_FILE, "w") as f:
            json.dump(payload, f, indent=2)

    # ── UI Construction ───────────────────────────────────────────
    def _build_ui(self):
        # Glow bars at top
        top_bar = tk.Canvas(self.root, bg=BG, highlightthickness=0, height=4)
        top_bar.place(x=0, y=0, width=1100, height=4)
        top_bar.create_rectangle(0, 0, 1100, 2, fill=ACCENT,  outline="")
        top_bar.create_rectangle(0, 2, 1100, 4, fill=ACCENT2, outline="")

        # ── Header ──────────────────────────────────────────────
        hdr = tk.Frame(self.root, bg=PANEL, height=72)
        hdr.place(x=0, y=4, width=1100, height=72)
        tk.Frame(hdr, bg=ACCENT, width=4).place(x=0, y=0, width=4, height=72)

        tk.Label(hdr, text="⏱  TIME SLOT MANAGER",
                 font=(FONT_MONO, 20, "bold"), bg=PANEL, fg=ACCENT
                 ).place(x=22, y=12)
        tk.Label(hdr, text="Define · Assign · Activate Attendance Windows",
                 font=(FONT_MONO, 9), bg=PANEL, fg=MUTED
                 ).place(x=26, y=46)

        # Live clock
        self.clock_var = tk.StringVar()
        tk.Label(hdr, textvariable=self.clock_var,
                 font=(FONT_MONO, 22, "bold"), bg=PANEL, fg=ACCENT
                 ).place(x=860, y=18)

        # Status bar
        sbar = tk.Frame(self.root, bg="#0d0d18", height=26)
        sbar.place(x=0, y=76, width=1100, height=26)
        self.status_var = tk.StringVar(value="● READY")
        tk.Label(sbar, textvariable=self.status_var,
                 font=(FONT_MONO, 9), bg="#0d0d18", fg=SUCCESS
                 ).place(x=18, y=4)

        # ── Left Panel: Slot List ───────────────────────────────
        left = tk.Frame(self.root, bg=CARD,
                        highlightbackground=BORDER, highlightthickness=1)
        left.place(x=20, y=115, width=480, height=560)

        tk.Label(left, text="AVAILABLE SLOTS",
                 font=(FONT_MONO, 10, "bold"), bg=CARD, fg=MUTED
                 ).place(x=16, y=12)
        tk.Frame(left, bg=BORDER, height=1).place(x=0, y=34, width=480, height=1)

        # Scrollable list
        list_frame = tk.Frame(left, bg=CARD)
        list_frame.place(x=0, y=38, width=480, height=440)

        self.slot_canvas = tk.Canvas(list_frame, bg=CARD,
                                     highlightthickness=0, width=460)
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical",
                                  command=self.slot_canvas.yview)
        self.slot_frame = tk.Frame(self.slot_canvas, bg=CARD)
        self.slot_frame.bind("<Configure>",
            lambda e: self.slot_canvas.configure(
                scrollregion=self.slot_canvas.bbox("all")))

        self.slot_canvas.create_window((0, 0), window=self.slot_frame, anchor="nw")
        self.slot_canvas.configure(yscrollcommand=scrollbar.set)
        self.slot_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bottom buttons inside left panel
        btn_row = tk.Frame(left, bg=CARD)
        btn_row.place(x=10, y=490, width=460, height=50)
        self._mk_btn(btn_row, "＋ NEW",    self._new_slot,    ACCENT,  0)
        self._mk_btn(btn_row, "✎ EDIT",   self._edit_slot,   ACCENT2, 1)
        self._mk_btn(btn_row, "✕ DELETE", self._delete_slot, DANGER,  2)

        # ── Right Panel: Slot Editor ────────────────────────────
        right = tk.Frame(self.root, bg=CARD,
                         highlightbackground=BORDER, highlightthickness=1)
        right.place(x=520, y=115, width=560, height=560)

        tk.Label(right, text="SLOT EDITOR",
                 font=(FONT_MONO, 10, "bold"), bg=CARD, fg=MUTED
                 ).place(x=16, y=12)
        tk.Frame(right, bg=BORDER, height=1).place(x=0, y=34, width=560, height=1)

        y = 55
        # Slot Name
        self._field_label(right, "SLOT NAME", y)
        self.ent_name = self._mk_entry(right, y + 22, width=520)

        y += 72
        # Start Time
        self._field_label(right, "START TIME", y)
        start_frame = tk.Frame(right, bg=CARD)
        start_frame.place(x=16, y=y+22, width=520, height=36)
        self.spin_sh = self._mk_spin(start_frame, 0, 23, 0)
        tk.Label(start_frame, text=":", font=(FONT_MONO, 18, "bold"),
                 bg=CARD, fg=ACCENT).pack(side="left")
        self.spin_sm = self._mk_spin(start_frame, 0, 59, 0)

        y += 72
        # End Time
        self._field_label(right, "END TIME", y)
        end_frame = tk.Frame(right, bg=CARD)
        end_frame.place(x=16, y=y+22, width=520, height=36)
        self.spin_eh = self._mk_spin(end_frame, 0, 23, 8)
        tk.Label(end_frame, text=":", font=(FONT_MONO, 18, "bold"),
                 bg=CARD, fg=ACCENT).pack(side="left")
        self.spin_em = self._mk_spin(end_frame, 0, 59, 0)

        y += 72
        # Color picker (simple preset swatches)
        self._field_label(right, "SLOT COLOR", y)
        swatch_row = tk.Frame(right, bg=CARD)
        swatch_row.place(x=16, y=y+22, width=520, height=36)
        self.selected_color = tk.StringVar(value=ACCENT)
        self._build_swatches(swatch_row)

        y += 80
        # Duration preview
        self._field_label(right, "DURATION PREVIEW", y)
        self.dur_var = tk.StringVar(value="—")
        tk.Label(right, textvariable=self.dur_var,
                 font=(FONT_MONO, 14, "bold"), bg=CARD, fg=SUCCESS
                 ).place(x=16, y=y+24)

        # Bind spinboxes to update duration
        for sp in (self.spin_sh, self.spin_sm, self.spin_eh, self.spin_em):
            sp.bind("<ButtonRelease-1>", self._update_duration)
            sp.bind("<KeyRelease>",      self._update_duration)

        y += 70
        # Action buttons
        ab = tk.Frame(right, bg=CARD)
        ab.place(x=16, y=y, width=528, height=44)
        self._mk_btn2(ab, "💾 SAVE SLOT",   self._save_slot,    ACCENT,  0)
        self._mk_btn2(ab, "✔ ACTIVATE",     self._activate_slot, SUCCESS, 1)
        self._mk_btn2(ab, "↺ CLEAR",        self._clear_form,   MUTED,   2)

        # ── Active Slot Banner ──────────────────────────────────
        self.banner_frame = tk.Frame(self.root, bg="#0d2a1a",
                                     highlightbackground=SUCCESS,
                                     highlightthickness=1)
        self.banner_frame.place(x=20, y=688, width=1060, height=50)
        self.banner_var = tk.StringVar(value="No active slot selected")
        tk.Label(self.banner_frame, text="ACTIVE SLOT ▶",
                 font=(FONT_MONO, 10, "bold"), bg="#0d2a1a", fg=SUCCESS
                 ).place(x=16, y=13)
        tk.Label(self.banner_frame, textvariable=self.banner_var,
                 font=(FONT_MONO, 13, "bold"), bg="#0d2a1a", fg=TEXT
                 ).place(x=165, y=13)

        # Footer
        footer = tk.Frame(self.root, bg=PANEL, height=20)
        footer.place(x=0, y=740, width=1100, height=20)
        tk.Frame(footer, bg=ACCENT2, height=2).place(x=0, y=0, width=1100, height=2)
        tk.Label(footer, text="© Time Slot Manager  |  Face Recognition Attendance System  v2.0",
                 font=(FONT_MONO, 7), bg=PANEL, fg=MUTED).place(x=20, y=3)

    # ── Widget helpers ────────────────────────────────────────────
    def _field_label(self, parent, text, y):
        tk.Label(parent, text=text, font=(FONT_MONO, 8, "bold"),
                 bg=CARD, fg=MUTED).place(x=16, y=y)

    def _mk_entry(self, parent, y, width=520):
        e = tk.Entry(parent, font=(FONT_MONO, 13),
                     bg="#0d0d1a", fg=TEXT, insertbackground=ACCENT,
                     relief="flat", bd=0,
                     highlightbackground=BORDER,
                     highlightthickness=1)
        e.place(x=16, y=y, width=width, height=34)
        return e

    def _mk_spin(self, parent, frm, to, init):
        sv = tk.StringVar(value=f"{init:02d}")
        sp = tk.Spinbox(parent, from_=frm, to=to, format="%02.0f",
                        textvariable=sv, width=4,
                        font=(FONT_MONO, 18, "bold"),
                        bg="#0d0d1a", fg=ACCENT,
                        buttonbackground=PANEL,
                        relief="flat", bd=0,
                        highlightbackground=BORDER,
                        highlightthickness=1,
                        insertbackground=ACCENT)
        sp.pack(side="left", padx=4)
        return sp

    def _build_swatches(self, parent):
        colors = [ACCENT, ACCENT2, SUCCESS, WARNING, DANGER,
                  "#ff6b35", "#9b59b6", "#e91e63", "#03a9f4", "#cddc39"]
        self.swatch_btns = []
        for c in colors:
            b = tk.Label(parent, bg=c, width=3, height=1,
                         relief="flat", cursor="hand2",
                         highlightbackground=BG, highlightthickness=2)
            b.pack(side="left", padx=3)
            b.bind("<Button-1>", lambda e, col=c, btn=b: self._pick_color(col, btn))
            self.swatch_btns.append(b)
        # mark first as selected
        if self.swatch_btns:
            self.swatch_btns[0].config(highlightbackground=TEXT, highlightthickness=3)

    def _pick_color(self, color, btn):
        self.selected_color.set(color)
        for b in self.swatch_btns:
            b.config(highlightbackground=BG, highlightthickness=2)
        btn.config(highlightbackground=TEXT, highlightthickness=3)

    def _mk_btn(self, parent, text, cmd, color, col):
        tk.Button(parent, text=text, font=(FONT_MONO, 9, "bold"),
                  bg=color, fg="#000", activebackground="#fff",
                  activeforeground="#000", relief="flat", cursor="hand2",
                  command=cmd, bd=0
                  ).grid(row=0, column=col, padx=4, pady=4,
                         ipadx=8, ipady=4)

    def _mk_btn2(self, parent, text, cmd, color, col):
        tk.Button(parent, text=text, font=(FONT_MONO, 9, "bold"),
                  bg=color, fg="#000", activebackground="#fff",
                  activeforeground="#000", relief="flat", cursor="hand2",
                  command=cmd, bd=0
                  ).grid(row=0, column=col, padx=4, pady=4,
                         ipadx=10, ipady=6)

    # ── Slot List Rendering ───────────────────────────────────────
    def _refresh_slot_list(self):
        for w in self.slot_frame.winfo_children():
            w.destroy()

        active = self.active_slot_idx.get()

        for i, slot in enumerate(self.slots):
            color  = slot.get("color", ACCENT)
            is_act = (i == active)
            row_bg = "#0f1f0f" if is_act else CARD

            row = tk.Frame(self.slot_frame, bg=row_bg,
                           highlightbackground=color if is_act else BORDER,
                           highlightthickness=1 if is_act else 1)
            row.pack(fill="x", padx=6, pady=3)

            # Color indicator
            tk.Frame(row, bg=color, width=5).pack(side="left",
                                                   fill="y", padx=(0, 8))

            # Icon + name
            tk.Label(row, text="✔ " if is_act else "○ ",
                     font=(FONT_MONO, 10, "bold"),
                     bg=row_bg,
                     fg=SUCCESS if is_act else MUTED).pack(side="left")

            tk.Label(row, text=slot["name"],
                     font=(FONT_MONO, 11, "bold" if is_act else "normal"),
                     bg=row_bg, fg=TEXT, width=18, anchor="w").pack(side="left")

            tk.Label(row, text=f"{slot['start']}  →  {slot['end']}",
                     font=(FONT_MONO, 10),
                     bg=row_bg, fg=color).pack(side="left", padx=8)

            dur = self._calc_duration(slot["start"], slot["end"])
            tk.Label(row, text=f"({dur})",
                     font=(FONT_MONO, 8), bg=row_bg, fg=MUTED).pack(side="left")

            if is_act:
                tk.Label(row, text="● ACTIVE",
                         font=(FONT_MONO, 8, "bold"),
                         bg=row_bg, fg=SUCCESS).pack(side="right", padx=8)

            # Click to select for edit
            for child in [row] + row.winfo_children():
                child.bind("<Button-1>",
                           lambda e, idx=i: self._select_row(idx))

        self.slot_frame.update_idletasks()

    def _select_row(self, idx):
        self.selected_row = idx
        slot = self.slots[idx]
        # Populate editor
        self.ent_name.delete(0, "end")
        self.ent_name.insert(0, slot["name"])
        sh, sm = slot["start"].split(":")
        eh, em = slot["end"].split(":")
        self.spin_sh.delete(0, "end"); self.spin_sh.insert(0, sh)
        self.spin_sm.delete(0, "end"); self.spin_sm.insert(0, sm)
        self.spin_eh.delete(0, "end"); self.spin_eh.insert(0, eh)
        self.spin_em.delete(0, "end"); self.spin_em.insert(0, em)
        self.selected_color.set(slot.get("color", ACCENT))
        self._update_duration()
        self._set_status(f"● Editing: {slot['name']}", ACCENT)

    # ── CRUD Operations ───────────────────────────────────────────
    def _new_slot(self):
        self.selected_row = None
        self._clear_form()
        self._set_status("● New slot — fill in details and Save", ACCENT)

    def _edit_slot(self):
        if self.selected_row is None:
            messagebox.showwarning("Select Slot", "Please click a slot from the list to edit.")
            return
        self._set_status(f"● Editing slot #{self.selected_row+1}", ACCENT2)

    def _delete_slot(self):
        if self.selected_row is None:
            messagebox.showwarning("Select Slot", "Please click a slot to delete.")
            return
        name = self.slots[self.selected_row]["name"]
        if not messagebox.askyesno("Delete Slot", f"Delete '{name}'?"):
            return
        # Adjust active index
        act = self.active_slot_idx.get()
        if act == self.selected_row:
            self.active_slot_idx.set(-1)
        elif act > self.selected_row:
            self.active_slot_idx.set(act - 1)

        del self.slots[self.selected_row]
        self.selected_row = None
        self._save_slots()
        self._refresh_slot_list()
        self._clear_form()
        self._update_banner()
        self._set_status("● Slot deleted", DANGER)

    def _save_slot(self):
        name = self.ent_name.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Slot name cannot be empty.")
            return
        try:
            sh = int(self.spin_sh.get())
            sm = int(self.spin_sm.get())
            eh = int(self.spin_eh.get())
            em = int(self.spin_em.get())
        except ValueError:
            messagebox.showerror("Input Error", "Invalid time values.")
            return

        start = f"{sh:02d}:{sm:02d}"
        end   = f"{eh:02d}:{em:02d}"
        color = self.selected_color.get()

        new_slot = {"name": name, "start": start, "end": end, "color": color}

        if self.selected_row is not None:
            self.slots[self.selected_row] = new_slot
        else:
            self.slots.append(new_slot)
            self.selected_row = len(self.slots) - 1

        self._save_slots()
        self._refresh_slot_list()
        self._set_status(f"● Saved: {name}  ({start} → {end})", SUCCESS)

    def _activate_slot(self):
        if self.selected_row is None:
            messagebox.showwarning("Select Slot",
                                   "Select (click) a slot first, then click Activate.")
            return
        self.active_slot_idx.set(self.selected_row)
        self._save_slots()
        self._refresh_slot_list()
        self._update_banner()
        slot = self.slots[self.selected_row]
        self._set_status(f"✔ ACTIVATED: {slot['name']}  {slot['start']}–{slot['end']}", SUCCESS)

    def _clear_form(self):
        self.ent_name.delete(0, "end")
        self.spin_sh.delete(0, "end"); self.spin_sh.insert(0, "09")
        self.spin_sm.delete(0, "end"); self.spin_sm.insert(0, "00")
        self.spin_eh.delete(0, "end"); self.spin_eh.insert(0, "17")
        self.spin_em.delete(0, "end"); self.spin_em.insert(0, "00")
        self.selected_color.set(ACCENT)
        self.dur_var.set("—")
        self.selected_row = None

    # ── Helpers ───────────────────────────────────────────────────
    def _calc_duration(self, start, end):
        try:
            fmt = "%H:%M"
            s = datetime.strptime(start, fmt)
            e = datetime.strptime(end,   fmt)
            if e <= s:
                e += timedelta(days=1)   # overnight shift
            diff = e - s
            h, rem = divmod(int(diff.total_seconds()), 3600)
            m = rem // 60
            return f"{h}h {m:02d}m"
        except Exception:
            return "?"

    def _update_duration(self, _event=None):
        try:
            start = f"{int(self.spin_sh.get()):02d}:{int(self.spin_sm.get()):02d}"
            end   = f"{int(self.spin_eh.get()):02d}:{int(self.spin_em.get()):02d}"
            self.dur_var.set(f"{self._calc_duration(start, end)}  ({start} → {end})")
        except Exception:
            self.dur_var.set("—")

    def _update_banner(self):
        act = self.active_slot_idx.get()
        if 0 <= act < len(self.slots):
            s = self.slots[act]
            self.banner_var.set(
                f"{s['name']}   |   {s['start']}  →  {s['end']}   |   "
                f"Duration: {self._calc_duration(s['start'], s['end'])}"
            )
        else:
            self.banner_var.set("No active slot selected")

    def _set_status(self, msg, color=SUCCESS):
        self.status_var.set(msg)
        # find the label and update fg
        for w in self.root.winfo_children():
            if isinstance(w, tk.Frame):
                for lbl in w.winfo_children():
                    if isinstance(lbl, tk.Label) and lbl.cget("textvariable"):
                        if str(lbl.cget("textvariable")) == str(self.status_var):
                            lbl.config(fg=color)

    def _tick(self):
        self.clock_var.set(datetime.now().strftime("%H:%M:%S"))
        self.root.after(1000, self._tick)


# ── Public helper so attendance.py can import the active slot ────
def get_active_slot(slot_file="time_slots.json"):
    """Returns the active slot dict or None."""
    if os.path.exists(slot_file):
        with open(slot_file) as f:
            data = json.load(f)
        return data.get("active_slot")
    return None


# ── Standalone entry ─────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = TimeSlotManager(root)
    root.mainloop()
