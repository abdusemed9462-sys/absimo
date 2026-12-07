[12/7/2026 11:31 PM] .السَّجِينُ: tkinter as tk
from tkinter import ttk, messagebox

class StudentManagementApp:
    def init(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("950x580")
        self.root.configure(bg="#f0f4f8")

        # In-memory data storage (list of dicts)
        self.students = []

        # Styling
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#2b579a", foreground="white")
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=26)

        # Title Header
        title_lbl = tk.Label(
            self.root,
            text="Student Management System",
            font=("Segoe UI", 18, "bold"),
            bg="#2b579a",
            fg="white",
            pady=10
        )
        title_lbl.pack(fill=tk.X)

        # Main Container Frame
        main_frame = tk.Frame(self.root, bg="#f0f4f8", padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Configure grid weights for responsive layout
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(0, weight=1)

        # ================= LEFT FRAME: FORM & BUTTONS =================
        form_frame = tk.LabelFrame(
            main_frame,
            text="Student Registration Form",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#2b579a",
            padx=15,
            pady=15
        )
        form_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        # Variables
        self.id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.gender_var = tk.StringVar()
        self.dept_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.phone_var = tk.StringVar()

        # Input Fields (Entry & Combobox) arranged with Grid
        fields = [
            ("Student ID *:", self.id_var, "entry", None),
            ("Full Name *:", self.name_var, "entry", None),
            ("Gender *:", self.gender_var, "combo", ["Male", "Female"]),
            ("Department *:", self.dept_var, "combo", ["Computer Science", "Information Technology", "Software Engineering", "Electrical Engineering", "Business"]),
            ("Email *:", self.email_var, "entry", None),
            ("Phone:", self.phone_var, "entry", None),
        ]

        for row_idx, (label_text, var, widget_type, options) in enumerate(fields):
            lbl = tk.Label(form_frame, text=label_text, font=("Segoe UI", 10), bg="white", anchor="w")
            lbl.grid(row=row_idx, column=0, sticky="w", pady=8, padx=(0, 10))

            if widget_type == "entry":
                entry = ttk.Entry(form_frame, textvariable=var, font=("Segoe UI", 10), width=25)
                entry.grid(row=row_idx, column=1, sticky="ew", pady=8)
            elif widget_type == "combo":
                combo = ttk.Combobox(form_frame, textvariable=var, values=options, state="readonly", font=("Segoe UI", 10), width=23)
                combo.grid(row=row_idx, column=1, sticky="ew", pady=8)

        # Buttons Frame inside Form Frame
        btn_frame = tk.Frame(form_frame, bg="white", pady=15)
        btn_frame.grid(row=len(fields), column=0, columnspan=2, sticky="ew")
        btn_frame.columnconfigure((0, 1), weight=1)

        tk.Button(btn_frame, text="Register", command=self.add_student, bg="#28a745", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", pady=6).grid(row=0, column=0, sticky="ew", padx=4, pady=4)
        tk.Button(btn_frame, text="Update", command=self.update_student, bg="#007bff", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", pady=6).grid(row=0, column=1, sticky="ew", padx=4, pady=4)
[12/7/2026 11:31 PM] .السَّجِينُ: tk.Button(btn_frame, text="Delete Selected", command=self.delete_student, bg="#dc3545", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", pady=6).grid(row=1, column=0, sticky="ew", padx=4, pady=4)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_fields, bg="#6c757d", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", pady=6).grid(row=1, column=1, sticky="ew", padx=4, pady=4)

        # ================= RIGHT FRAME: SEARCH & TREEVIEW =================
        table_frame = tk.LabelFrame(
            main_frame,
            text="Student Records",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#2b579a",
            padx=15,
            pady=15
        )
        table_frame.grid(row=0, column=1, sticky="nsew")
        table_frame.rowconfigure(1, weight=1)
        table_frame.columnconfigure(0, weight=1)

        # Search Bar Frame
        search_frame = tk.Frame(table_frame, bg="white")
        search_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 10))

        tk.Label(search_frame, text="Search By:", font=("Segoe UI", 10), bg="white").grid(row=0, column=0, padx=(0, 5))
        self.search_by_var = tk.StringVar(value="Student ID")
        search_combo = ttk.Combobox(search_frame, textvariable=self.search_by_var, values=["Student ID", "Full Name", "Department"], state="readonly", width=13, font=("Segoe UI", 10))
        search_combo.grid(row=0, column=1, padx=5)

        self.search_txt_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_txt_var, font=("Segoe UI", 10), width=20)
        search_entry.grid(row=0, column=2, padx=5)

        tk.Button(search_frame, text="Search", command=self.search_student, bg="#2b579a", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=3).grid(row=0, column=3, padx=5)
        tk.Button(search_frame, text="Show All", command=self.show_all, bg="#6c757d", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=3).grid(row=0, column=4, padx=5)

        # Treeview Table (selectmode="extended" allows selecting single or multiple rows)
        columns = ("id", "name", "gender", "dept", "email", "phone")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="extended")

        headers = {
            "id": ("Student ID", 90),
            "name": ("Full Name", 140),
            "gender": ("Gender", 70),
            "dept": ("Department", 140),
            "email": ("Email", 150),
            "phone": ("Phone", 100),
        }

        for col, (text, width) in headers.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor="center")

        # Scrollbars
        y_scroll = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        x_scroll = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        self.tree.grid(row=1, column=0, sticky="nsew")
        y_scroll.grid(row=1, column=1, sticky="ns")
        x_scroll.grid(row=2, column=0, sticky="ew")

        # Bind row click to fill form
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

    # ================= CRUD & VALIDATION METHODS =================
    def add_student(self):
        sid = self.id_var.get().strip()
        name = self.name_var.get().strip()
        gender = self.gender_var.get().strip()
        dept = self.dept_var.get().strip()
        email = self.email_var.get().strip()
        phone = self.phone_var.get().strip()

        # 1. Validation: Prevent registration when required fields are empty
        if not sid or not name or not gender or not dept or not email:
            messagebox.showwarning("Validation Error", "Please fill in all required fields marked with (*).")
            return
[12/7/2026 11:31 PM] .السَّجِينُ: # 2. Validation: Prevent duplicate data (Student ID or Email)
        for student in self.students:
            if student["id"].lower() == sid.lower():
                messagebox.showerror("Duplicate Error", f"Student ID '{sid}' already exists!")
                return
            if student["email"].lower() == email.lower():
                messagebox.showerror("Duplicate Error", f"Email '{email}' is already registered!")
                return

        # Save record
        record = {"id": sid, "name": name, "gender": gender, "dept": dept, "email": email, "phone": phone}
        self.students.append(record)
        self.refresh_table(self.students)
        self.clear_fields()

        # 3. Validation: Display success message after successful registration
        messagebox.showinfo("Success", f"Student '{name}' has been registered successfully!")

    def update_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a student record from the table to update.")
            return

        sid = self.id_var.get().strip()
        name = self.name_var.get().strip()
        gender = self.gender_var.get().strip()
        dept = self.dept_var.get().strip()
        email = self.email_var.get().strip()
        phone = self.phone_var.get().strip()

        if not sid or not name or not gender or not dept or not email:
            messagebox.showwarning("Validation Error", "Required fields cannot be empty.")
            return

        original_id = str(self.tree.item(selected[0])["values"][0])

        # Prevent duplicate ID/Email when updating
        for student in self.students:
            if student["id"] != original_id:
                if student["id"].lower() == sid.lower():
                    messagebox.showerror("Duplicate Error", f"Student ID '{sid}' already exists!")
                    return
                if student["email"].lower() == email.lower():
                    messagebox.showerror("Duplicate Error", f"Email '{email}' is already registered!")
                    return
