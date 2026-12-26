import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime
import json
import os

class SchoolManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("School Management System")
        self.root.geometry("1400x900")
        self.root.configure(bg='#f0f0f0')
        
        # Data storage (in real app, use database)
        self.users = {
            'admin': {'password': 'admin123', 'role': 'management'},
            'teacher1': {'password': 'teacher123', 'role': 'teacher', 'name': 'John Smith'},
            'parent1': {'password': 'parent123', 'role': 'parent', 'name': 'Mary Johnson', 'student_id': 'S001'},
            'kpo1': {'password': 'kpo123', 'role': 'kpo', 'name': 'Data Entry'}
        }
        
        self.students = {}
        self.teachers = {}
        self.current_user = None
        self.current_role = None
        
        self.create_login_screen()
    
    def create_login_screen(self):
        """Create login screen"""
        self.clear_screen()
        
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title_label = tk.Label(main_frame, text="School Management System", 
                              font=('Arial', 28, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(pady=(100, 30))
        
        login_frame = tk.Frame(main_frame, bg='white', padx=40, pady=40)
        login_frame.pack(pady=20)
        
        tk.Label(login_frame, text="Username:", font=('Arial', 12), bg='white').grid(row=0, column=0, sticky='w', pady=10)
        self.username_entry = tk.Entry(login_frame, font=('Arial', 12), width=30)
        self.username_entry.grid(row=0, column=1, pady=10, padx=10)
        
        tk.Label(login_frame, text="Password:", font=('Arial', 12), bg='white').grid(row=1, column=0, sticky='w', pady=10)
        self.password_entry = tk.Entry(login_frame, font=('Arial', 12), width=30, show='*')
        self.password_entry.grid(row=1, column=1, pady=10, padx=10)
        
        login_btn = tk.Button(login_frame, text="Login", font=('Arial', 12, 'bold'), 
                             bg='#3498db', fg='white', width=15, command=self.login)
        login_btn.grid(row=2, column=0, columnspan=2, pady=20)
        
        demo_text = """
Demo Credentials:
Admin: admin / admin123
Teacher: teacher1 / teacher123
Parent: parent1 / parent123
KPO: kpo1 / kpo123
"""
        tk.Label(main_frame, text=demo_text, font=('Arial', 9), fg='white', 
                bg='#2c3e50', justify='left').pack(pady=20)
    
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username in self.users and self.users[username]['password'] == password:
            self.current_user = username
            self.current_role = self.users[username]['role']
            
            if self.current_role == 'parent':
                self.show_parent_dashboard()
            elif self.current_role == 'teacher':
                self.show_teacher_dashboard()
            elif self.current_role == 'management':
                self.show_management_dashboard()
            elif self.current_role == 'kpo':
                self.show_kpo_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password!")
    
    def logout(self):
        self.current_user = None
        self.current_role = None
        self.create_login_screen()
    
    def create_header(self, title):
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text=title, font=('Arial', 16, 'bold'), 
                fg='white', bg='#2c3e50').pack(side=tk.LEFT, padx=20, pady=15)
        
        logout_btn = tk.Button(header_frame, text="Logout", font=('Arial', 10), 
                              bg='#e74c3c', fg='white', command=self.logout)
        logout_btn.pack(side=tk.RIGHT, padx=20, pady=15)
    
    def show_parent_dashboard(self):
        """Show Parent Dashboard with graphs and charts"""
        self.clear_screen()
        self.create_header(f"Parent Dashboard - {self.users[self.current_user]['name']}")
        
        content_frame = tk.Frame(self.root, bg='#ecf0f1')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        student_id = self.users[self.current_user].get('student_id', 'S001')
        student_name = self.students.get(student_id, {}).get('name', 'Student Name')
        
        info_frame = tk.Frame(content_frame, bg='white', relief='raised', bd=2)
        info_frame.pack(fill=tk.X, pady=(0, 20))
        tk.Label(info_frame, text=f"Student: {student_name} (ID: {student_id})", 
                font=('Arial', 14, 'bold'), bg='white').pack(pady=10)
        
        charts_frame = tk.Frame(content_frame, bg='#ecf0f1')
        charts_frame.pack(fill=tk.BOTH, expand=True)
        
        # Attendance Chart
        attendance_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        attendance_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(attendance_frame, text="Monthly Attendance", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig1, ax1 = plt.subplots(figsize=(4, 3))
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        attendance = [95, 92, 98, 90, 96, 94]
        colors = ['#3498db' if a >= 90 else '#e74c3c' for a in attendance]
        ax1.bar(months, attendance, color=colors)
        ax1.set_ylabel('Attendance %')
        ax1.set_ylim(0, 100)
        ax1.axhline(y=90, color='red', linestyle='--', label='Min Required')
        ax1.legend()
        
        canvas1 = FigureCanvasTkAgg(fig1, master=attendance_frame)
        canvas1.draw()
        canvas1.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Fees Chart
        fees_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        fees_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(fees_frame, text="Fees Status", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig2, ax2 = plt.subplots(figsize=(4, 3))
        fees_categories = ['Paid', 'Pending', 'Overdue']
        fees_values = [75, 15, 10]
        fees_colors = ['#2ecc71', '#f39c12', '#e74c3c']
        ax2.pie(fees_values, labels=fees_categories, autopct='%1.1f%%', colors=fees_colors)
        ax2.set_title('Fee Distribution')
        
        canvas2 = FigureCanvasTkAgg(fig2, master=fees_frame)
        canvas2.draw()
        canvas2.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Results Chart
        results_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        results_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(results_frame, text="Academic Results", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig3, ax3 = plt.subplots(figsize=(4, 3))
        subjects = ['Math', 'Science', 'English', 'History', 'Art']
        marks = [85, 90, 78, 88, 92]
        ax3.bar(subjects, marks, color='#9b59b6')
        ax3.set_ylabel('Marks (%)')
        ax3.set_ylim(0, 100)
        ax3.axhline(y=80, color='green', linestyle='--', label='Average')
        ax3.legend()
        
        canvas3 = FigureCanvasTkAgg(fig3, master=results_frame)
        canvas3.draw()
        canvas3.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def show_teacher_dashboard(self):
        """Show Teacher Dashboard with graphs and charts"""
        self.clear_screen()
        self.create_header(f"Teacher Dashboard - {self.users[self.current_user]['name']}")
        
        content_frame = tk.Frame(self.root, bg='#ecf0f1')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        teacher_name = self.users[self.current_user].get('name', 'Teacher')
        info_frame = tk.Frame(content_frame, bg='white', relief='raised', bd=2)
        info_frame.pack(fill=tk.X, pady=(0, 20))
        tk.Label(info_frame, text=f"Teacher: {teacher_name}", 
                font=('Arial', 14, 'bold'), bg='white').pack(pady=10)
        
        charts_frame = tk.Frame(content_frame, bg='#ecf0f1')
        charts_frame.pack(fill=tk.BOTH, expand=True)
        
        # Attendance Chart
        attendance_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        attendance_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(attendance_frame, text="Class Attendance (Monthly)", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig1, ax1 = plt.subplots(figsize=(4, 3))
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        avg_attendance = [88, 91, 85, 93, 90, 92]
        ax1.plot(months, avg_attendance, marker='o', color='#3498db', linewidth=2)
        ax1.fill_between(range(len(months)), avg_attendance, alpha=0.3, color='#3498db')
        ax1.set_ylabel('Avg Attendance %')
        ax1.set_ylim(0, 100)
        ax1.grid(True, alpha=0.3)
        
        canvas1 = FigureCanvasTkAgg(fig1, master=attendance_frame)
        canvas1.draw()
        canvas1.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Salary Chart
        salary_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        salary_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(salary_frame, text="Salary Breakdown", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig2, ax2 = plt.subplots(figsize=(4, 3))
        components = ['Base\nSalary', 'Overtime', 'Incentive', 'Deductions']
        values = [5000, 800, 500, -300]
        colors = ['#2ecc71', '#3498db', '#9b59b6', '#e74c3c']
        ax2.bar(components, values, color=colors)
        ax2.set_ylabel('Amount ($)')
        ax2.axhline(y=0, color='black', linewidth=0.5)
        
        canvas2 = FigureCanvasTkAgg(fig2, master=salary_frame)
        canvas2.draw()
        canvas2.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Overtime & Incentives Pie Chart
        overtime_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        overtime_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(overtime_frame, text="Additional Earnings", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig3, ax3 = plt.subplots(figsize=(4, 3))
        earning_types = ['Overtime', 'Incentive', 'Bonus']
        earning_values = [800, 500, 300]
        earning_colors = ['#3498db', '#9b59b6', '#f39c12']
        ax3.pie(earning_values, labels=earning_types, autopct='%1.1f%%', colors=earning_colors)
        ax3.set_title('Extra Income Distribution')
        
        canvas3 = FigureCanvasTkAgg(fig3, master=overtime_frame)
        canvas3.draw()
        canvas3.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def show_management_dashboard(self):
        """Show School Management Dashboard with graphs and charts"""
        self.clear_screen()
        self.create_header("School Management Dashboard")
        
        content_frame = tk.Frame(self.root, bg='#ecf0f1')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        summary_frame = tk.Frame(content_frame, bg='#ecf0f1')
        summary_frame.pack(fill=tk.X, pady=(0, 20))
        
        students_card = tk.Frame(summary_frame, bg='#3498db', relief='raised', bd=2)
        students_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        tk.Label(students_card, text="Total Students", font=('Arial', 12), 
                fg='white', bg='#3498db').pack(pady=5)
        tk.Label(students_card, text=str(len(self.students)), font=('Arial', 24, 'bold'), 
                fg='white', bg='#3498db').pack(pady=5)
        
        teachers_card = tk.Frame(summary_frame, bg='#2ecc71', relief='raised', bd=2)
        teachers_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        tk.Label(teachers_card, text="Total Teachers", font=('Arial', 12), 
                fg='white', bg='#2ecc71').pack(pady=5)
        tk.Label(teachers_card, text=str(len(self.teachers)), font=('Arial', 24, 'bold'), 
                fg='white', bg='#2ecc71').pack(pady=5)
        
        revenue_card = tk.Frame(summary_frame, bg='#9b59b6', relief='raised', bd=2)
        revenue_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        tk.Label(revenue_card, text="Monthly Revenue", font=('Arial', 12), 
                fg='white', bg='#9b59b6').pack(pady=5)
        tk.Label(revenue_card, text="$45,000", font=('Arial', 24, 'bold'), 
                fg='white', bg='#9b59b6').pack(pady=5)
        
        charts_frame = tk.Frame(content_frame, bg='#ecf0f1')
        charts_frame.pack(fill=tk.BOTH, expand=True)
        
        # Enrollment Trends
        enrollment_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        enrollment_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(enrollment_frame, text="Enrollment Trends", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig1, ax1 = plt.subplots(figsize=(4, 3))
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        enrollments = [120, 125, 130, 128, 135, 140]
        ax1.plot(months, enrollments, marker='s', color='#3498db', linewidth=2, markersize=8)
        ax1.fill_between(range(len(months)), enrollments, alpha=0.3, color='#3498db')
        ax1.set_ylabel('Number of Students')
        ax1.grid(True, alpha=0.3)
        
        canvas1 = FigureCanvasTkAgg(fig1, master=enrollment_frame)
        canvas1.draw()
        canvas1.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Department Distribution
        dept_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        dept_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(dept_frame, text="Department Distribution", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig2, ax2 = plt.subplots(figsize=(4, 3))
        departments = ['Science', 'Arts', 'Commerce', 'Sports', 'Others']
        counts = [35, 25, 20, 10, 10]
        colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6']
        ax2.pie(counts, labels=departments, autopct='%1.1f%%', colors=colors)
        ax2.set_title('Student Distribution')
        
        canvas2 = FigureCanvasTkAgg(fig2, master=dept_frame)
        canvas2.draw()
        canvas2.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Financial Overview
        finance_frame = tk.Frame(charts_frame, bg='white', relief='raised', bd=2)
        finance_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        tk.Label(finance_frame, text="Financial Overview", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=5)
        
        fig3, ax3 = plt.subplots(figsize=(4, 3))
        categories = ['Revenue', 'Expenses', 'Profit']
        values = [45000, 32000, 13000]
        bar_colors = ['#2ecc71', '#e74c3c', '#3498db']
        ax3.bar(categories, values, color=bar_colors)
        ax3.set_ylabel('Amount ($)')
        
        canvas3 = FigureCanvasTkAgg(fig3, master=finance_frame)
        canvas3.draw()
        canvas3.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def show_kpo_dashboard(self):
        """Show KPO Dashboard with data entry forms"""
        self.clear_screen()
        self.create_header("KPO Dashboard - Data Entry")
        
        content_frame = tk.Frame(self.root, bg='#ecf0f1')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tab_frame = tk.Frame(content_frame, bg='#ecf0f1')
        tab_frame.pack(fill=tk.X, pady=(0, 10))
        
        btn_style = {'font': ('Arial', 11, 'bold'), 'width': 20, 'height': 2}
        
        student_btn = tk.Button(tab_frame, text="Register Student", bg='#3498db', 
                               fg='white', command=lambda: self.show_student_registration(content_frame), **btn_style)
        student_btn.pack(side=tk.LEFT, padx=5)
        
        teacher_btn = tk.Button(tab_frame, text="Register Teacher", bg='#2ecc71', 
                               fg='white', command=lambda: self.show_teacher_registration(content_frame), **btn_style)
        teacher_btn.pack(side=tk.LEFT, padx=5)
        
        view_btn = tk.Button(tab_frame, text="View Records", bg='#9b59b6', 
                            fg='white', command=lambda: self.show_records(content_frame), **btn_style)
        view_btn.pack(side=tk.LEFT, padx=5)
        
        self.show_kpo_instructions(content_frame)
    
    def show_kpo_instructions(self, parent_frame):
        for widget in parent_frame.winfo_children():
            if isinstance(widget, tk.Frame) and widget != parent_frame.winfo_children()[0]:
                widget.destroy()
        
        instruction_frame = tk.Frame(parent_frame, bg='white', relief='raised', bd=2)
        instruction_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(instruction_frame, text="Welcome to KPO Data Entry Module", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
        
        instructions = """
Instructions:
• Click 'Register Student' to add new student records
• Click 'Register Teacher' to add new teacher records  
• Click 'View Records' to see existing data
• All fields marked with * are mandatory
• Ensure accurate data entry for proper system functioning
        """
        
        tk.Label(instruction_frame, text=instructions, font=('Arial', 11), 
                bg='white', justify='left').pack(pady=10, padx=20)
    
    def show_student_registration(self, parent_frame):
        for widget in parent_frame.winfo_children():
            if isinstance(widget, tk.Frame) and widget != parent_frame.winfo_children()[0]:
                widget.destroy()
        
        form_frame = tk.Frame(parent_frame, bg='white', relief='raised', bd=2, padx=30, pady=30)
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(form_frame, text="Student Registration Form", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=(0, 20))
        
        fields = [
            ('Student ID*', 'entry'),
            ('Full Name*', 'entry'),
            ('Date of Birth', 'entry'),
            ('Gender', 'combobox', ['Male', 'Female', 'Other']),
            ('Grade/Class*', 'combobox', ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']),
            ('Section', 'combobox', ['A', 'B', 'C', 'D']),
            ('Parent/Guardian Name*', 'entry'),
            ('Contact Number*', 'entry'),
            ('Email', 'entry'),
            ('Address', 'text')
        ]
        
        self.student_entries = {}
        
        for field_info in fields:
            field_frame = tk.Frame(form_frame, bg='white')
            field_frame.pack(fill=tk.X, pady=5)
            
            label = field_info[0]
            field_type = field_info[1]
            
            tk.Label(field_frame, text=label, font=('Arial', 10), bg='white', 
                    width=20, anchor='w').pack(side=tk.LEFT)
            
            if field_type == 'entry':
                entry = tk.Entry(field_frame, font=('Arial', 10), width=30)
                entry.pack(side=tk.LEFT, padx=5)
                self.student_entries[label.replace('*', '')] = entry
            elif field_type == 'combobox':
                combo = ttk.Combobox(field_frame, values=field_info[2], 
                                    font=('Arial', 10), width=28, state='readonly')
                combo.pack(side=tk.LEFT, padx=5)
                self.student_entries[label.replace('*', '')] = combo
            elif field_type == 'text':
                text = tk.Text(field_frame, font=('Arial', 10), width=30, height=3)
                text.pack(side=tk.LEFT, padx=5)
                self.student_entries[label] = text
        
        submit_btn = tk.Button(form_frame, text="Register Student", font=('Arial', 12, 'bold'),
                              bg='#2ecc71', fg='white', width=20, 
                              command=self.register_student)
        submit_btn.pack(pady=20)
    
    def register_student(self):
        student_id = self.student_entries['Student ID'].get().strip()
        name = self.student_entries['Full Name'].get().strip()
        
        if not student_id or not name:
            messagebox.showerror("Error", "Student ID and Name are required!")
            return
        
        student_data = {
            'id': student_id,
            'name': name,
            'dob': self.student_entries['Date of Birth'].get(),
            'gender': self.student_entries['Gender'].get(),
            'grade': self.student_entries['Grade/Class'].get(),
            'section': self.student_entries['Section'].get(),
            'parent_name': self.student_entries['Parent/Guardian Name'].get(),
            'contact': self.student_entries['Contact Number'].get(),
            'email': self.student_entries['Email'].get(),
            'address': self.student_entries['Address'].get('1.0', 'end-1c')
        }
        
        self.students[student_id] = student_data
        messagebox.showinfo("Success", f"Student '{name}' registered successfully!\nStudent ID: {student_id}")
        
        for key, widget in self.student_entries.items():
            if isinstance(widget, tk.Entry):
                widget.delete(0, tk.END)
            elif isinstance(widget, ttk.Combobox):
                widget.set('')
            elif isinstance(widget, tk.Text):
                widget.delete('1.0', tk.END)
    
    def show_teacher_registration(self, parent_frame):
        for widget in parent_frame.winfo_children():
            if isinstance(widget, tk.Frame) and widget != parent_frame.winfo_children()[0]:
                widget.destroy()
        
        form_frame = tk.Frame(parent_frame, bg='white', relief='raised', bd=2, padx=30, pady=30)
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(form_frame, text="Teacher Registration Form", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=(0, 20))
        
        fields = [
            ('Teacher ID*', 'entry'),
            ('Full Name*', 'entry'),
            ('Date of Birth', 'entry'),
            ('Gender', 'combobox', ['Male', 'Female', 'Other']),
            ('Subject*', 'entry'),
            ('Department*', 'combobox', ['Science', 'Arts', 'Commerce', 'Sports', 'Languages']),
            ('Qualification', 'entry'),
            ('Experience (Years)', 'entry'),
            ('Contact Number*', 'entry'),
            ('Email*', 'entry'),
            ('Address', 'text')
        ]
        
        self.teacher_entries = {}
        
        for field_info in fields:
            field_frame = tk.Frame(form_frame, bg='white')
            field_frame.pack(fill=tk.X, pady=5)
            
            label = field_info[0]
            field_type = field_info[1]
            
            tk.Label(field_frame, text=label, font=('Arial', 10), bg='white', 
                    width=20, anchor='w').pack(side=tk.LEFT)
            
            if field_type == 'entry':
                entry = tk.Entry(field_frame, font=('Arial', 10), width=30)
                entry.pack(side=tk.LEFT, padx=5)
                self.teacher_entries[label.replace('*', '')] = entry
            elif field_type == 'combobox':
                combo = ttk.Combobox(field_frame, values=field_info[2], 
                                    font=('Arial', 10), width=28, state='readonly')
                combo.pack(side=tk.LEFT, padx=5)
                self.teacher_entries[label.replace('*', '')] = combo
            elif field_type == 'text':
                text = tk.Text(field_frame, font=('Arial', 10), width=30, height=3)
                text.pack(side=tk.LEFT, padx=5)
                self.teacher_entries[label] = text
        
        submit_btn = tk.Button(form_frame, text="Register Teacher", font=('Arial', 12, 'bold'),
                              bg='#2ecc71', fg='white', width=20, 
                              command=self.register_teacher)
        submit_btn.pack(pady=20)
    
    def register_teacher(self):
        teacher_id = self.teacher_entries['Teacher ID'].get().strip()
        name = self.teacher_entries['Full Name'].get().strip()
        
        if not teacher_id or not name:
            messagebox.showerror("Error", "Teacher ID and Name are required!")
            return
        
        teacher_data = {
            'id': teacher_id,
            'name': name,
            'dob': self.teacher_entries['Date of Birth'].get(),
            'gender': self.teacher_entries['Gender'].get(),
            'subject': self.teacher_entries['Subject'].get(),
            'department': self.teacher_entries['Department'].get(),
            'qualification': self.teacher_entries['Qualification'].get(),
            'experience': self.teacher_entries['Experience (Years)'].get(),
            'contact': self.teacher_entries['Contact Number'].get(),
            'email': self.teacher_entries['Email'].get(),
            'address': self.teacher_entries['Address'].get('1.0', 'end-1c')
        }
        
        self.teachers[teacher_id] = teacher_data
        messagebox.showinfo("Success", f"Teacher '{name}' registered successfully!\nTeacher ID: {teacher_id}")
        
        for key, widget in self.teacher_entries.items():
            if isinstance(widget, tk.Entry):
                widget.delete(0, tk.END)
            elif isinstance(widget, ttk.Combobox):
                widget.set('')
            elif isinstance(widget, tk.Text):
                widget.delete('1.0', tk.END)
    
    def show_records(self, parent_frame):
        for widget in parent_frame.winfo_children():
            if isinstance(widget, tk.Frame) and widget != parent_frame.winfo_children()[0]:
                widget.destroy()
        
        tab_frame = tk.Frame(parent_frame, bg='#ecf0f1')
        tab_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Button(tab_frame, text="Students", font=('Arial', 11, 'bold'),
                 bg='#3498db', fg='white', width=15,
                 command=lambda: self.display_students(parent_frame)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(tab_frame, text="Teachers", font=('Arial', 11, 'bold'),
                 bg='#2ecc71', fg='white', width=15,
                 command=lambda: self.display_teachers(parent_frame)).pack(side=tk.LEFT, padx=5)
        
        self.display_students(parent_frame)
    
    def display_students(self, parent_frame):
        for widget in parent_frame.winfo_children():
            if isinstance(widget, ttk.Treeview) or (isinstance(widget, tk.Frame) and 
               any(isinstance(w, ttk.Treeview) for w in widget.winfo_children())):
                widget.destroy()
        
        table_frame = tk.Frame(parent_frame, bg='white', relief='raised', bd=2)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(table_frame, text="Registered Students", 
                font=('Arial', 14, 'bold'), bg='white').pack(pady=10)
        
        columns = ('ID', 'Name', 'Grade', 'Section', 'Parent', 'Contact')
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120, anchor='center')
        
        for student_id, data in self.students.items():
            tree.insert('', 'end', values=(
                data['id'], data['name'], data.get('grade', ''),
                data.get('section', ''), data.get('parent_name', ''),
                data.get('contact', '')
            ))
        
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
    
    def display_teachers(self, parent_frame):
        for widget in parent_frame.winfo_children():
            if isinstance(widget, ttk.Treeview) or (isinstance(widget, tk.Frame) and 
               any(isinstance(w, ttk.Treeview) for w in widget.winfo_children())):
                widget.destroy()
        
        table_frame = tk.Frame(parent_frame, bg='white', relief='raised', bd=2)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(table_frame, text="Registered Teachers", 
                font=('Arial', 14, 'bold'), bg='white').pack(pady=10)
        
        columns = ('ID', 'Name', 'Subject', 'Department', 'Contact', 'Email')
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120, anchor='center')
        
        for teacher_id, data in self.teachers.items():
            tree.insert('', 'end', values=(
                data['id'], data['name'], data.get('subject', ''),
                data.get('department', ''), data.get('contact', ''),
                data.get('email', '')
            ))
        
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = SchoolManagementSystem(root)
    root.mainloop()
