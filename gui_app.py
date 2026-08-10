import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

# ─────────────────────────── DB CONFIG ───────────────────────────
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "bhumi123",
    "database": "emp_management",
    "port":     3306,
}

# ─────────────────────────── COLORS ──────────────────────────────
BG          = "#F0F4FF"
SIDEBAR_TOP = "#4F46E5"
WHITE       = "#FFFFFF"
CARD1       = "#6366F1"
CARD2       = "#EC4899"
CARD3       = "#F59E0B"
CARD4       = "#10B981"
TEXT_DARK   = "#1E1B4B"
TEXT_MED    = "#4B5563"
TEXT_LIGHT  = "#9CA3AF"
ACCENT      = "#4F46E5"
ACCENT2     = "#7C3AED"
SUCCESS     = "#10B981"
DANGER      = "#EF4444"
WARNING     = "#F59E0B"
INPUT_BG    = "#FFFFFF"
INPUT_BORDER= "#C7D2FE"
ROW_ODD     = "#FFFFFF"
ROW_EVEN    = "#EEF2FF"
HEADER_BG   = "#4F46E5"
BORDER_CARD = "#E0E7FF"

import mysql.connector
from mysql.connector import Error

# ─────────────────────────── DATABASE ────────────────────────────
class Database:
    def __init__(self):
        self.conn = None
        self.cursor = None

    def connect(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)
        self.cursor = self.conn.cursor(dictionary=True)

    def disconnect(self):
        if self.cursor: self.cursor.close()
        if self.conn and self.conn.is_connected(): self.conn.close()

    def execute(self, q, p=None):
        self.cursor.execute(q, p or ())
        self.conn.commit()
        return self.cursor.lastrowid

    def fetch_all(self, q, p=None):
        self.cursor.execute(q, p or ())
        return self.cursor.fetchall()

    def fetch_one(self, q, p=None):
        self.cursor.execute(q, p or ())
        return self.cursor.fetchone()

db = Database()
try:
    db.connect()
except Error as e:
    import sys
    messagebox.showerror("Connection Error", f"Cannot connect to MySQL:\n{e}")
    sys.exit()

# ─────────────────────────── HELPERS ─────────────────────────────
def get_departments():
    rows = db.fetch_all("SELECT dept_id, dept_name FROM departments")
    return {r["dept_name"]: r["dept_id"] for r in rows}

def pill_button(parent, text, cmd, bg=ACCENT, fg=WHITE, padx=18, pady=9, font_size=10):
    btn = tk.Button(parent, text=text, command=cmd,
                    bg=bg, fg=fg, font=("Segoe UI", font_size, "bold"),
                    relief="flat", bd=0, cursor="hand2",
                    padx=padx, pady=pady,
                    activebackground=ACCENT2, activeforeground=WHITE)
    btn.bind("<Enter>", lambda e: btn.config(bg=ACCENT2))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn

def fancy_entry(parent, ph="", w=30):
    frame = tk.Frame(parent, bg=WHITE, highlightthickness=2,
                     highlightbackground=INPUT_BORDER,
                     highlightcolor=ACCENT)
    e = tk.Entry(frame, bg=WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 11), relief="flat", bd=6,
                 insertbackground=ACCENT, width=w)
    e.pack(fill="x")
    if ph:
        e.insert(0, ph)
        e.config(fg=TEXT_LIGHT)
        def fi(ev, p=ph):
            if e.get() == p:
                e.delete(0, "end")
                e.config(fg=TEXT_DARK)
            frame.config(highlightbackground=ACCENT)
        def fo(ev, p=ph):
            if not e.get():
                e.insert(0, p)
                e.config(fg=TEXT_LIGHT)
            frame.config(highlightbackground=INPUT_BORDER)
        e.bind("<FocusIn>", fi)
        e.bind("<FocusOut>", fo)
    return frame, e

# ─────────────────────────── MAIN APP ────────────────────────────
class EMS(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Employee Management System")
        self.geometry("1280x750")
        self.resizable(True, True)
        self.configure(bg=BG)
        self._build_layout()
        self.show_dashboard()

    def _build_layout(self):
        # ── Sidebar ──
        self.sidebar = tk.Frame(self, width=230, bg=SIDEBAR_TOP)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo
        logo = tk.Frame(self.sidebar, bg=SIDEBAR_TOP, pady=22)
        logo.pack(fill="x")
        ic = tk.Canvas(logo, width=52, height=52, bg=SIDEBAR_TOP, highlightthickness=0)
        ic.create_oval(2, 2, 50, 50, fill=WHITE, outline="")
        ic.create_text(26, 26, text="👤", font=("Segoe UI", 20))
        ic.pack()
        tk.Label(logo, text="EMS Pro", bg=SIDEBAR_TOP, fg=WHITE,
                 font=("Segoe UI", 16, "bold")).pack(pady=(6,0))
        tk.Label(logo, text="Management System", bg=SIDEBAR_TOP,
                 fg="#C4B5FD", font=("Segoe UI", 9)).pack()

        tk.Frame(self.sidebar, bg="#6D28D9", height=1).pack(fill="x", padx=18, pady=8)

        self.nav_btns = {}
        for icon, name, cmd in [
            ("🏠", "Dashboard",    self.show_dashboard),
            ("➕", "Add Employee",  self.show_add),
            ("👥", "All Employees", self.show_all),
            ("🔍", "Search",        self.show_search),
            ("💰", "Salary Update", self.show_salary),
            ("📊", "Reports",       self.show_reports),
        ]:
            self._nav_btn(icon, name, cmd)

        tk.Frame(self.sidebar, bg="#6D28D9", height=1).pack(fill="x", padx=18, pady=8, side="bottom")
        bot = tk.Frame(self.sidebar, bg="#3730A3", pady=12)
        bot.pack(fill="x", side="bottom")
        tk.Label(bot, text="👩‍💼  Bhumika Lokare", bg="#3730A3", fg=WHITE,
                 font=("Segoe UI", 10, "bold")).pack()
        tk.Label(bot, text="Administrator", bg="#3730A3",
                 fg="#A5B4FC", font=("Segoe UI", 9)).pack()

        # ── Main ──
        main = tk.Frame(self, bg=BG)
        main.pack(side="left", fill="both", expand=True)

        topbar = tk.Frame(main, bg=WHITE, height=58,
                          highlightthickness=1, highlightbackground="#E5E7EB")
        topbar.pack(fill="x")
        topbar.pack_propagate(False)
        self.page_title_var = tk.StringVar(value="Dashboard")
        tk.Label(topbar, textvariable=self.page_title_var, bg=WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 14, "bold"), padx=28).pack(side="left", fill="y")
        tk.Label(topbar, text=f"📅  {date.today().strftime('%d %B %Y')}",
                 bg=WHITE, fg=TEXT_MED, font=("Segoe UI", 10),
                 padx=24).pack(side="right", fill="y")

        self.content = tk.Frame(main, bg=BG)
        self.content.pack(fill="both", expand=True, padx=26, pady=18)

    def _nav_btn(self, icon, name, cmd):
        def click():
            cmd()
            for n, b in self.nav_btns.items():
                b.config(bg=WHITE if n == name else SIDEBAR_TOP,
                         fg=ACCENT if n == name else WHITE)
        btn = tk.Button(self.sidebar, text=f"  {icon}   {name}",
                        command=click, bg=SIDEBAR_TOP, fg=WHITE,
                        font=("Segoe UI", 11), relief="flat", bd=0,
                        anchor="w", padx=20, pady=13, cursor="hand2",
                        activebackground=WHITE, activeforeground=ACCENT)
        btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#5B21B6") if b.cget("bg") != WHITE else None)
        btn.bind("<Leave>", lambda e, b=btn, n=name: b.config(
            bg=WHITE if self.nav_btns.get(n) and self.nav_btns[n].cget("bg") == WHITE else SIDEBAR_TOP))
        btn.pack(fill="x")
        self.nav_btns[name] = btn

    def clear(self):
        for w in self.content.winfo_children():
            w.destroy()

    # ══════════════ DASHBOARD ══════════════
    def show_dashboard(self):
        self.clear()
        self.page_title_var.set("Dashboard")

        total  = db.fetch_one("SELECT COUNT(*) AS c FROM employees")["c"]
        depts  = db.fetch_one("SELECT COUNT(*) AS c FROM departments")["c"]
        avg    = db.fetch_one("SELECT ROUND(AVG(salary),0) AS c FROM employees")["c"] or 0
        active = db.fetch_one("SELECT COUNT(*) AS c FROM employees WHERE status='Active'")["c"]

        cr = tk.Frame(self.content, bg=BG)
        cr.pack(fill="x", pady=(0, 18))

        for icon, title, val, accent, light in [
            ("👥", "Total Employees", str(total),    CARD1, "#EDE9FE"),
            ("🏢", "Departments",     str(depts),    CARD2, "#FCE7F3"),
            ("💰", "Average Salary",  f"₹{avg:,}",  CARD3, "#FEF3C7"),
            ("✅", "Active Staff",    str(active),   CARD4, "#D1FAE5"),
        ]:
            card = tk.Frame(cr, bg=WHITE,
                            highlightthickness=2, highlightbackground=light)
            card.pack(side="left", fill="both", expand=True, padx=(0,14), ipady=8)
            tp = tk.Frame(card, bg=WHITE, pady=14)
            tp.pack(fill="x", padx=18)
            ic = tk.Canvas(tp, width=48, height=48, bg=WHITE, highlightthickness=0)
            ic.create_oval(0, 0, 48, 48, fill=light, outline="")
            ic.create_text(24, 24, text=icon, font=("Segoe UI", 18))
            ic.pack(side="left")
            inf = tk.Frame(tp, bg=WHITE)
            inf.pack(side="left", padx=12)
            tk.Label(inf, text=val, bg=WHITE, fg=accent,
                     font=("Segoe UI", 26, "bold")).pack(anchor="w")
            tk.Label(inf, text=title, bg=WHITE, fg=TEXT_MED,
                     font=("Segoe UI", 10)).pack(anchor="w")
            tk.Frame(card, bg=accent, height=4).pack(fill="x", side="bottom")

        rf = tk.Frame(self.content, bg=WHITE,
                      highlightthickness=1, highlightbackground=BORDER_CARD)
        rf.pack(fill="both", expand=True)
        hdr = tk.Frame(rf, bg=WHITE, pady=12, padx=20)
        hdr.pack(fill="x")
        tk.Label(hdr, text="🕐  Recent Employees", bg=WHITE, fg=TEXT_DARK,
                 font=("Segoe UI", 12, "bold")).pack(side="left")
        pill_button(hdr, "View All →", self.show_all, bg=ACCENT, pady=6).pack(side="right")
        tk.Frame(rf, bg=BORDER_CARD, height=1).pack(fill="x")
        rows = db.fetch_all("""
            SELECT e.emp_id, CONCAT(e.first_name,' ',e.last_name) AS name,
                   e.position, d.dept_name, e.salary, e.status
            FROM employees e LEFT JOIN departments d ON e.dept_id=d.dept_id
            ORDER BY e.emp_id DESC LIMIT 6
        """)
        self._table(rf, ["ID","Full Name","Position","Department","Salary","Status"],
                    rows, ["emp_id","name","position","dept_name","salary","status"])

    # ══════════════ ADD EMPLOYEE ══════════════
    def show_add(self):
        self.clear()
        self.page_title_var.set("Add Employee")

        outer = tk.Frame(self.content, bg=WHITE,
                         highlightthickness=2, highlightbackground=BORDER_CARD)
        outer.pack(fill="x")

        hdr = tk.Frame(outer, bg=ACCENT, pady=16, padx=26)
        hdr.pack(fill="x")
        tk.Label(hdr, text="➕  New Employee Registration",
                 bg=ACCENT, fg=WHITE, font=("Segoe UI", 13, "bold")).pack(side="left")

        body = tk.Frame(outer, bg=WHITE, padx=30, pady=22)
        body.pack(fill="x")

        fields = {}

        def fgroup(parent, lbl, key, ph="", is_combo=False, opts=None, cvar=None):
            col = tk.Frame(parent, bg=WHITE)
            col.pack(side="left", fill="x", expand=True, padx=(0, 18))
            tk.Label(col, text=lbl, bg=WHITE, fg=TEXT_MED,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 4))
            if is_combo:
                cb = ttk.Combobox(col, textvariable=cvar, values=opts,
                                  state="readonly", font=("Segoe UI", 11))
                cb.pack(fill="x", ipady=7)
                fields[key] = cvar
            else:
                f, e = fancy_entry(col, ph=ph, w=28)
                f.pack(fill="x")
                fields[key] = e

        r1 = tk.Frame(body, bg=WHITE); r1.pack(fill="x", pady=5)
        fgroup(r1, "First Name *",   "first_name", "e.g. Priya")
        fgroup(r1, "Last Name *",    "last_name",  "e.g. Sharma")

        r2 = tk.Frame(body, bg=WHITE); r2.pack(fill="x", pady=5)
        fgroup(r2, "Email Address *","email",   "e.g. priya@company.com")
        fgroup(r2, "Phone Number",   "phone",   "e.g. 9876543210")

        r3 = tk.Frame(body, bg=WHITE); r3.pack(fill="x", pady=5)
        fgroup(r3, "Job Position *", "position","e.g. Software Engineer")
        fgroup(r3, "Hire Date *",    "hire_date","YYYY-MM-DD")

        r4 = tk.Frame(body, bg=WHITE); r4.pack(fill="x", pady=5)
        fgroup(r4, "Salary (₹) *",  "salary",  "e.g. 75000")
        dv = tk.StringVar()
        dl = list(get_departments().keys())
        dv.set(dl[0] if dl else "")
        fgroup(r4, "Department *",   "dept", is_combo=True, opts=dl, cvar=dv)

        r5 = tk.Frame(body, bg=WHITE); r5.pack(fill="x", pady=5)
        sv = tk.StringVar(value="Active")
        fgroup(r5, "Status", "status", is_combo=True,
               opts=["Active","Inactive","On Leave"], cvar=sv)
        tk.Frame(r5, bg=WHITE).pack(side="left", fill="x", expand=True)

        msg_var = tk.StringVar()
        msg_lbl = tk.Label(body, textvariable=msg_var, bg=WHITE, font=("Segoe UI", 10))
        msg_lbl.pack(pady=4)

        def save():
            try:
                fname = fields["first_name"].get().strip()
                lname = fields["last_name"].get().strip()
                email = fields["email"].get().strip()
                phone = fields["phone"].get().strip()
                pos   = fields["position"].get().strip()
                hdate = fields["hire_date"].get().strip()
                sal   = fields["salary"].get().strip()
                dept_n= fields["dept"].get()
                stat  = fields["status"].get()

                skip = {"e.g. Priya","e.g. Sharma","e.g. priya@company.com",
                        "e.g. Software Engineer","YYYY-MM-DD","e.g. 75000"}
                for v in [fname, lname, email, pos, hdate, sal]:
                    if not v or v in skip:
                        msg_var.set("⚠️  Fill all required fields (*).")
                        msg_lbl.config(fg=WARNING); return

                dept_id = get_departments().get(dept_n)
                salary  = float(sal)
                emp_id  = db.execute("""
                    INSERT INTO employees
                    (first_name,last_name,email,phone,dept_id,position,hire_date,salary,status)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """, (fname, lname, email, phone, dept_id, pos, hdate, salary, stat))
                db.execute(
                    "INSERT INTO salaries (emp_id,amount,effective_date) VALUES (%s,%s,%s)",
                    (emp_id, salary, hdate))
                msg_var.set(f"✅  {fname} {lname} added! (ID: {emp_id})")
                msg_lbl.config(fg=SUCCESS)
                for k, w in fields.items():
                    if isinstance(w, tk.Entry): w.delete(0, "end")
            except ValueError:
                msg_var.set("⚠️  Salary must be a number.")
                msg_lbl.config(fg=DANGER)
            except Error as ex:
                msg_var.set(f"❌  {ex}")
                msg_lbl.config(fg=DANGER)

        bf = tk.Frame(body, bg=WHITE); bf.pack(pady=(8,0))
        pill_button(bf, "💾   Save Employee", save,
                    bg=SUCCESS, pady=11, padx=24, font_size=11).pack(side="left", padx=8)
        pill_button(bf, "🔄  Clear",
                    lambda: [w.delete(0,"end") for w in fields.values() if isinstance(w,tk.Entry)],
                    bg=TEXT_MED, pady=11, padx=16).pack(side="left")

    # ══════════════ ALL EMPLOYEES ══════════════
    def show_all(self):
        self.clear()
        self.page_title_var.set("All Employees")

        top = tk.Frame(self.content, bg=BG)
        top.pack(fill="x", pady=(0, 10))
        _, se = fancy_entry(top, ph="🔍  Filter by name, email, department...", w=44)
        se.master.pack(side="left", padx=(0, 10))
        pill_button(top, "🔄 Refresh", lambda: load(), bg=ACCENT, pady=8).pack(side="left", padx=(0,8))
        pill_button(top, "➕ Add New", self.show_add, bg=SUCCESS, pady=8).pack(side="left")
        count_var = tk.StringVar()
        tk.Label(top, textvariable=count_var, bg=BG, fg=TEXT_MED,
                 font=("Segoe UI", 10)).pack(side="right")

        card = tk.Frame(self.content, bg=WHITE,
                        highlightthickness=1, highlightbackground=BORDER_CARD)
        card.pack(fill="both", expand=True)

        def load(kw=""):
            for w in card.winfo_children(): w.destroy()
            if kw and kw != "🔍  Filter by name, email, department...":
                k = f"%{kw}%"
                rows = db.fetch_all("""
                    SELECT e.emp_id, CONCAT(e.first_name,' ',e.last_name) AS name,
                           e.email, e.position, d.dept_name, e.salary, e.status
                    FROM employees e LEFT JOIN departments d ON e.dept_id=d.dept_id
                    WHERE e.first_name LIKE %s OR e.last_name LIKE %s
                       OR e.email LIKE %s OR d.dept_name LIKE %s ORDER BY e.emp_id
                """, (k,k,k,k))
            else:
                rows = db.fetch_all("""
                    SELECT e.emp_id, CONCAT(e.first_name,' ',e.last_name) AS name,
                           e.email, e.position, d.dept_name, e.salary, e.status
                    FROM employees e LEFT JOIN departments d ON e.dept_id=d.dept_id
                    ORDER BY e.emp_id
                """)
            count_var.set(f"  {len(rows)} record(s)")
            self._table(card,
                ["ID","Full Name","Email","Position","Department","Salary","Status"],
                rows, ["emp_id","name","email","position","dept_name","salary","status"],
                actions=True, reload=lambda: load(se.get()))

        se.bind("<KeyRelease>", lambda e: load(se.get()))
        load()

    # ══════════════ SEARCH ══════════════
    def show_search(self):
        self.clear()
        self.page_title_var.set("Search Employees")

        card = tk.Frame(self.content, bg=WHITE,
                        highlightthickness=2, highlightbackground=BORDER_CARD)
        card.pack(fill="x", pady=(0, 14))
        hdr = tk.Frame(card, bg=ACCENT, pady=14, padx=20)
        hdr.pack(fill="x")
        tk.Label(hdr, text="🔍  Search Employees",
                 bg=ACCENT, fg=WHITE, font=("Segoe UI", 13, "bold")).pack(side="left")

        body = tk.Frame(card, bg=WHITE, padx=24, pady=16)
        body.pack(fill="x")
        tk.Label(body, text="Search keyword  (name / email / department / position)",
                 bg=WHITE, fg=TEXT_MED, font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0,6))
        row = tk.Frame(body, bg=WHITE); row.pack(fill="x")
        _, se = fancy_entry(row, w=50)
        se.master.pack(side="left", padx=(0,10))

        rf = tk.Frame(self.content, bg=WHITE,
                      highlightthickness=1, highlightbackground=BORDER_CARD)
        rf.pack(fill="both", expand=True)

        def search():
            for w in rf.winfo_children(): w.destroy()
            kw = se.get().strip()
            if not kw: return
            k = f"%{kw}%"
            rows = db.fetch_all("""
                SELECT e.emp_id, CONCAT(e.first_name,' ',e.last_name) AS name,
                       e.email, e.position, d.dept_name, e.salary, e.status
                FROM employees e LEFT JOIN departments d ON e.dept_id=d.dept_id
                WHERE e.first_name LIKE %s OR e.last_name LIKE %s
                   OR e.email LIKE %s OR d.dept_name LIKE %s OR e.position LIKE %s
            """, (k,k,k,k,k))
            tk.Label(rf, text=f"  {len(rows)} result(s) for '{kw}'",
                     bg=WHITE, fg=TEXT_MED, font=("Segoe UI",10), pady=8).pack(anchor="w")
            tk.Frame(rf, bg=BORDER_CARD, height=1).pack(fill="x")
            self._table(rf,
                ["ID","Full Name","Email","Position","Department","Salary","Status"],
                rows, ["emp_id","name","email","position","dept_name","salary","status"])

        pill_button(row, "🔍  Search", search, bg=ACCENT, pady=8).pack(side="left")
        se.bind("<Return>", lambda e: search())

    # ══════════════ SALARY UPDATE ══════════════
    def show_salary(self):
        self.clear()
        self.page_title_var.set("Salary Update")

        card = tk.Frame(self.content, bg=WHITE,
                        highlightthickness=2, highlightbackground=BORDER_CARD)
        card.pack(fill="x")
        hdr = tk.Frame(card, bg="#065F46", pady=16, padx=24)
        hdr.pack(fill="x")
        tk.Label(hdr, text="💰  Update Employee Salary",
                 bg="#065F46", fg=WHITE, font=("Segoe UI", 13, "bold")).pack(side="left")

        body = tk.Frame(card, bg=WHITE, padx=32, pady=24)
        body.pack(fill="x")

        def mf(lbl_text):
            col = tk.Frame(body, bg=WHITE); col.pack(fill="x", pady=7)
            tk.Label(col, text=lbl_text, bg=WHITE, fg=TEXT_MED,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0,4))
            f, e = fancy_entry(col, w=40); f.pack(anchor="w")
            return e

        id_e  = mf("Employee ID")
        sal_e = mf("New Salary (₹)")

        info_card = tk.Frame(body, bg="#ECFDF5",
                             highlightthickness=1, highlightbackground="#6EE7B7",
                             pady=12, padx=16)
        info_var  = tk.StringVar(value="  Enter Employee ID above to see current details")
        tk.Label(info_card, textvariable=info_var, bg="#ECFDF5", fg="#065F46",
                 font=("Segoe UI", 11)).pack(anchor="w")
        info_card.pack(fill="x", pady=8)

        def lookup(_=None):
            eid = id_e.get().strip()
            if not eid or not eid.isdigit(): return
            emp = db.fetch_one(
                "SELECT CONCAT(first_name,' ',last_name) AS name, position, salary FROM employees WHERE emp_id=%s",
                (int(eid),))
            info_var.set(f"  👤 {emp['name']}  |  {emp['position']}  |  Current: ₹{emp['salary']:,.2f}" if emp else "  ❌ Not found")

        id_e.bind("<FocusOut>", lookup)
        id_e.bind("<Return>",   lookup)

        msg_var = tk.StringVar()
        msg_lbl = tk.Label(body, textvariable=msg_var, bg=WHITE, font=("Segoe UI", 10))
        msg_lbl.pack(pady=4)

        def update():
            try:
                eid = int(id_e.get().strip())
                new = float(sal_e.get().strip())
                db.execute("UPDATE employees SET salary=%s WHERE emp_id=%s", (new, eid))
                db.execute("INSERT INTO salaries (emp_id,amount,effective_date) VALUES (%s,%s,%s)",
                           (eid, new, date.today()))
                msg_var.set(f"✅  Salary updated to ₹{new:,.2f}!")
                msg_lbl.config(fg=SUCCESS)
                lookup()
            except ValueError:
                msg_var.set("⚠️  Enter valid numbers.")
                msg_lbl.config(fg=WARNING)
            except Error as ex:
                msg_var.set(f"❌  {ex}")
                msg_lbl.config(fg=DANGER)

        pill_button(body, "💾  Update Salary", update,
                    bg=SUCCESS, pady=11, padx=24, font_size=11).pack(anchor="w", pady=8)

    # ══════════════ REPORTS ══════════════
    def show_reports(self):
        self.clear()
        self.page_title_var.set("Reports")

        tab_bar = tk.Frame(self.content, bg=BG)
        tab_bar.pack(fill="x", pady=(0,12))
        self.rpt_frame = tk.Frame(self.content, bg=WHITE,
                                   highlightthickness=1, highlightbackground=BORDER_CARD)
        self.rpt_frame.pack(fill="both", expand=True)

        tab_btns = {}
        tabs_def = [
            ("🏢  Department", self._rpt_dept),
            ("💰  Salary",     self._rpt_salary),
            ("📋  History",    self._rpt_history),
        ]

        def show_tab(name, fn):
            for n, b in tab_btns.items():
                b.config(bg=WHITE, fg=TEXT_MED)
            tab_btns[name].config(bg=ACCENT, fg=WHITE)
            for w in self.rpt_frame.winfo_children(): w.destroy()
            fn()

        for tname, tfn in tabs_def:
            b = tk.Button(tab_bar, text=tname,
                          bg=WHITE, fg=TEXT_MED,
                          font=("Segoe UI", 10, "bold"), relief="flat", bd=0,
                          padx=20, pady=10, cursor="hand2",
                          highlightthickness=2, highlightbackground=BORDER_CARD)
            b.pack(side="left", padx=(0, 8))
            tab_btns[tname] = b

        for tname, tfn in tabs_def:
            tab_btns[tname].config(command=lambda n=tname, f=tfn: show_tab(n, f))

        show_tab(tabs_def[0][0], tabs_def[0][1])

    def _rpt_dept(self):
        rows = db.fetch_all("""
            SELECT d.dept_name, COUNT(e.emp_id) AS employees,
                   ROUND(AVG(e.salary),2) AS avg_salary,
                   MAX(e.salary) AS max_salary, MIN(e.salary) AS min_salary
            FROM departments d LEFT JOIN employees e ON d.dept_id=e.dept_id
            GROUP BY d.dept_name
        """)
        self._table(self.rpt_frame,
            ["Department","Employees","Avg Salary","Max Salary","Min Salary"],
            rows, ["dept_name","employees","avg_salary","max_salary","min_salary"])

    def _rpt_salary(self):
        rows = db.fetch_all("""
            SELECT e.emp_id, CONCAT(e.first_name,' ',e.last_name) AS name,
                   e.position, d.dept_name, e.salary, e.status
            FROM employees e LEFT JOIN departments d ON e.dept_id=d.dept_id
            ORDER BY e.salary DESC
        """)
        self._table(self.rpt_frame,
            ["ID","Name","Position","Department","Salary","Status"],
            rows, ["emp_id","name","position","dept_name","salary","status"])

    def _rpt_history(self):
        rows = db.fetch_all("""
            SELECT s.salary_id, CONCAT(e.first_name,' ',e.last_name) AS name,
                   s.amount, s.effective_date
            FROM salaries s JOIN employees e ON s.emp_id=e.emp_id
            ORDER BY s.effective_date DESC
        """)
        self._table(self.rpt_frame,
            ["#","Employee","Amount","Effective Date"],
            rows, ["salary_id","name","amount","effective_date"])

    # ══════════════ TABLE ══════════════
    def _table(self, parent, headers, rows, keys=None, actions=False, reload=None):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Bright.Treeview",
                        background=WHITE, foreground=TEXT_DARK,
                        fieldbackground=WHITE, rowheight=38,
                        font=("Segoe UI", 10), borderwidth=0)
        style.configure("Bright.Treeview.Heading",
                        background=HEADER_BG, foreground=WHITE,
                        font=("Segoe UI", 10, "bold"), relief="flat", padding=8)
        style.map("Bright.Treeview",
                  background=[("selected","#EDE9FE")],
                  foreground=[("selected", ACCENT)])

        cols = headers + (["  Actions  "] if actions else [])
        wrap = tk.Frame(parent, bg=WHITE)
        wrap.pack(fill="both", expand=True)

        tree = ttk.Treeview(wrap, columns=cols, show="headings",
                            style="Bright.Treeview", height=15)

        widths = {"ID":55,"#":55,"Full Name":160,"Name":160,"Employee":160,
                  "Email":195,"Position":150,"Department":130,"Salary":105,
                  "Avg Salary":115,"Max Salary":115,"Min Salary":115,
                  "Amount":115,"Status":90,"Total Employees":130,
                  "Employees":100,"Effective Date":140,"  Actions  ":130}
        for h in cols:
            tree.heading(h, text=h)
            tree.column(h, width=widths.get(h,130),
                        anchor="center" if h in ("ID","#","Salary","Status",
                                                  "  Actions  ","Avg Salary",
                                                  "Max Salary","Min Salary",
                                                  "Employees","Amount") else "w",
                        stretch=True)

        if rows:
            for i, r in enumerate(rows):
                vals = [r.get(k,"") for k in keys] if keys else list(r.values())
                if actions: vals.append("✏️  Edit    🗑  Delete")
                tree.insert("","end", values=vals, tags=("odd" if i%2==0 else "even",))
        else:
            tree.insert("","end", values=["No records found"]+[""]*(len(cols)-1))

        tree.tag_configure("odd",  background=ROW_ODD)
        tree.tag_configure("even", background=ROW_EVEN)

        sby = ttk.Scrollbar(wrap, orient="vertical",   command=tree.yview)
        sbx = ttk.Scrollbar(wrap, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=sby.set, xscrollcommand=sbx.set)
        sby.pack(side="right",  fill="y")
        sbx.pack(side="bottom", fill="x")
        tree.pack(fill="both",  expand=True)

        if actions and reload:
            def on_click(event):
                col_id = tree.identify_column(event.x)
                region = tree.identify_region(event.x, event.y)
                if region == "cell" and col_id == f"#{len(cols)}":
                    item = tree.identify_row(event.y)
                    if not item: return
                    emp_id = tree.item(item)["values"][0]
                    menu = tk.Menu(self, tearoff=0, bg=WHITE, fg=TEXT_DARK,
                                   activebackground=ACCENT, activeforeground=WHITE,
                                   font=("Segoe UI",10), relief="flat", bd=1)
                    menu.add_command(label="  ✏️  Edit Employee  ",
                                     command=lambda: self._edit(emp_id, reload))
                    menu.add_separator()
                    menu.add_command(label="  🗑  Delete Employee  ",
                                     command=lambda: self._delete(emp_id, reload))
                    menu.tk_popup(event.x_root, event.y_root)
            tree.bind("<Button-1>", on_click)

    # ══════════════ EDIT POPUP ══════════════
    def _edit(self, emp_id, reload):
        emp = db.fetch_one("""
            SELECT e.*, d.dept_name FROM employees e
            LEFT JOIN departments d ON e.dept_id=d.dept_id WHERE e.emp_id=%s
        """, (emp_id,))
        if not emp: messagebox.showerror("Error","Not found."); return

        win = tk.Toplevel(self)
        win.title(f"Edit — ID {emp_id}")
        win.geometry("530x500")
        win.configure(bg=WHITE)
        win.grab_set()
        win.resizable(False,False)

        tk.Frame(win, bg=ACCENT, pady=16).pack(fill="x")
        tk.Label(win, text=f"✏️  Edit Employee  (ID: {emp_id})",
                 bg=ACCENT, fg=WHITE, font=("Segoe UI",13,"bold")).place(x=24,y=10)

        hdr2 = tk.Frame(win, bg=ACCENT, height=52)
        hdr2.pack(fill="x")
        tk.Label(hdr2, text=f"✏️  Edit Employee  (ID: {emp_id})",
                 bg=ACCENT, fg=WHITE, font=("Segoe UI",12,"bold"),
                 padx=24).pack(side="left", fill="y")

        body = tk.Frame(win, bg=WHITE, padx=28, pady=18)
        body.pack(fill="x")

        fields = {}
        for lbl_t, key in [("First Name","first_name"),("Last Name","last_name"),
                            ("Email","email"),("Phone","phone"),("Position","position")]:
            row = tk.Frame(body, bg=WHITE); row.pack(fill="x", pady=5)
            tk.Label(row, text=lbl_t, bg=WHITE, fg=TEXT_MED,
                     font=("Segoe UI",9,"bold"), width=13, anchor="w").pack(side="left")
            f, e = fancy_entry(row, w=30)
            e.insert(0, emp.get(key,"") or "")
            f.pack(side="left", fill="x", expand=True)
            fields[key] = e

        row = tk.Frame(body, bg=WHITE); row.pack(fill="x", pady=5)
        tk.Label(row, text="Status", bg=WHITE, fg=TEXT_MED,
                 font=("Segoe UI",9,"bold"), width=13, anchor="w").pack(side="left")
        sv = tk.StringVar(value=emp.get("status","Active"))
        ttk.Combobox(row, textvariable=sv, state="readonly",
                     values=["Active","Inactive","On Leave"],
                     font=("Segoe UI",10), width=28).pack(side="left", ipady=6)

        msg = tk.Label(win, text="", bg=WHITE, font=("Segoe UI",10))
        msg.pack(pady=4)

        def save():
            upd = {k: v.get().strip() for k,v in fields.items() if v.get().strip()}
            upd["status"] = sv.get()
            clause = ", ".join(f"{k}=%s" for k in upd)
            db.execute(f"UPDATE employees SET {clause} WHERE emp_id=%s",
                       list(upd.values())+[emp_id])
            msg.config(text="✅  Saved!", fg=SUCCESS)
            reload()
            win.after(900, win.destroy)

        bf = tk.Frame(win, bg=WHITE); bf.pack()
        pill_button(bf,"💾  Save Changes",save,bg=SUCCESS,pady=10,padx=20).pack(side="left",padx=8)
        pill_button(bf,"Cancel",win.destroy,bg=DANGER,pady=10,padx=16).pack(side="left")

    # ══════════════ DELETE ══════════════
    def _delete(self, emp_id, reload):
        emp = db.fetch_one(
            "SELECT CONCAT(first_name,' ',last_name) AS name FROM employees WHERE emp_id=%s",
            (emp_id,))
        name = emp["name"] if emp else f"ID {emp_id}"
        if messagebox.askyesno("⚠️ Confirm Delete",
                               f"Delete:\n\n👤  {name}  (ID: {emp_id})\n\nThis cannot be undone!",
                               icon="warning"):
            db.execute("DELETE FROM employees WHERE emp_id=%s", (emp_id,))
            messagebox.showinfo("Deleted", f"✅  {name} deleted.")
            reload()


if __name__ == "__main__":
    app = EMS()
    app.mainloop()
    db.disconnect()