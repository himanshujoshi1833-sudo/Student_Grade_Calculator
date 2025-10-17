# Import the necessary libraries for the GUI
import tkinter as tk
from tkinter import ttk, messagebox

#Student Class
class Student:
    def __init__(self, name, student_id):  #Initialize the student with their name, ID, and an empty dictionary for years and marks
        self._name = name # Store student name
        self._student_id = student_id # Store student ID
        self._years = {}  # A dictionary to store marks by year
        self._avg = 0.0 # Initialize average mark to 0
        self._grade = "N/A"  # Default grade is "Not Assigned"

    def add_marks(self, year, marks): # Add marks for a specific year and update the average and grade
        self._years[year] = marks # Store marks for the year
        self.compute_average() # Recalculate overall average after adding marks
        self.assign_grade() # Update grade based on the new average

    def compute_average(self):
        """Compute the overall average of all marks across years`"""
        total = 0
        count = 0
        # Loop through each year's marks to calculate the total marks and count the number of marks
        for marks in self._years.values():
            total += sum(marks) # Sum the marks for each year
            count += len(marks) # Count the number of marks
        # Calculate the overall average if there are marks, otherwise set it to 0
        self._avg = total / count if count > 0 else 0
        return self._avg

    def compute_year_average(self, year):
        """Compute the average for a specific year"""
        marks = self._years.get(year, [])  # Get the marks for the specified year
        # Calculate and return the average of marks for that year if any marks exist
        return sum(marks) / len(marks) if marks else 0

    def assign_grade(self):
        """Assign a grade based on the overall average"""
        avg = self._avg  # Use the calculated average
         # Assign a grade based on the average mark
        if avg >= 85:
            self._grade = "A"
        elif avg >= 70:
            self._grade = "B"  # Average from 70 to 84.99 will be graded B
        elif avg >= 50:
            self._grade = "C"
        elif avg >= 40:
            self._grade = "D"
        else:
            self._grade = "F"
        return self._grade

    def remark(self):
        """Return whether the student passed or failed based on the grade"""
        return "Pass" if self._grade != "F" else "Fail"
    # Getter methods to access the private attributes
    def get_name(self):
        return self._name

    def get_student_id(self):
        return self._student_id

    def get_years(self):
        return self._years

    def get_average(self):
        return self._avg

    def get_grade(self):
        return self._grade


# Tkinter App
class GradeApp(tk.Tk):
    def __init__(self):
        """Initialize the main GUI window"""
        super().__init__() 
        self.title("Student Grade Calculator") # Set window title
        self.geometry("950x600") # Set window size

        self.students = {}  # Dictionary to store students by their ID

        # Top Frame for Student Information
        top = ttk.Frame(self, padding=10) # Frame to contain student info fields
        top.pack(fill="x") # Pack the frame to the top of the window

        # Student name entry
        ttk.Label(top, text="Student Name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.name_var = tk.StringVar() # Variable for student name input
        ttk.Entry(top, textvariable=self.name_var, width=28).grid(row=0, column=1, padx=5, pady=5)

        # Student ID entry
        ttk.Label(top, text="Student ID:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.id_var = tk.StringVar()# Variable for student ID input
        ttk.Entry(top, textvariable=self.id_var, width=15).grid(row=0, column=3, padx=5, pady=5)

         # Year selection combobox
        ttk.Label(top, text="Select Year:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.year_var = tk.IntVar(value=1)# Default year is 1
        ttk.Combobox(top, textvariable=self.year_var, values=[1, 2, 3], state="readonly").grid(row=1, column=1, padx=5, pady=5)

        # Number of modules spinbox
        ttk.Label(top, text="Number of Modules:").grid(row=1, column=2, padx=5, pady=5, sticky="w")
        self.module_var = tk.IntVar(value=4)  # Default number of modules is 4
        ttk.Spinbox(top, from_=1, to=20, textvariable=self.module_var, width=6).grid(row=1, column=3, padx=5, pady=5)

        # Button to create input fields for marks based on the number of modules
        ttk.Button(top, text="Create/Update Fields", command=self.create_fields).grid(row=1, column=4, padx=8, pady=5)

        # Frame for Module Marks
        self.marks_frame = ttk.LabelFrame(self, text="Module Marks", padding=10)
        self.marks_frame.pack(fill="x", padx=10, pady=10) # List to hold the variables for each module mark input
        self.mark_vars = []

        # Buttons to Add/Update Summary and Clear Marks
        btn_frame = ttk.Frame(self) # Frame for buttons
        btn_frame.pack(fill="x", padx=10)
        ttk.Button(btn_frame, text="Add/Update Summary", command=self.add_to_summary).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Clear Marks", command=self.clear_marks).pack(side="left", padx=5)

        # Summary Table to display student grades
        table_box = ttk.LabelFrame(self, text="Summary", padding=10)
        table_box.pack(fill="both", expand=True, padx=10, pady=10)
        self.table = ttk.Treeview(
            table_box,
            columns=("name", "id", "year", "avg", "grade", "remark"),
            show="headings",
            height=10 # Limit to 10 rows
        )
        # Define the columns and their widths in the summary table
        for col, width in zip(["name", "id", "year", "avg", "grade", "remark"], [150, 100, 60, 120, 80, 80]):
            self.table.heading(col, text=col.title(), anchor="center") # Set column headers
            self.table.column(col, width=width, anchor="center")  # Set column widths
        self.table.pack(fill="both", expand=True)
        self.table.bind("<Double-1>", self.select_row) # Bind double click event for editing rows

        #Status Bar
        self.status = tk.StringVar(value="Ready") # Initialize status variable
        ttk.Label(self, textvariable=self.status).pack(fill="x", padx=10, pady=5) # Show status at the bottom

    # Functions 
    def create_fields(self):
        """Create input fields dynamically based on the number of modules"""
        for w in self.marks_frame.winfo_children():
            w.destroy() # Remove any existing input fields
        self.mark_vars.clear() # Clear any existing variables for marks

        count = self.module_var.get() # Get the number of modules from the spinbox
        for i in range(count):
            # Create a label and entry field for each module mark
            ttk.Label(self.marks_frame, text=f"Mark {i+1} (Year {self.year_var.get()}):").grid(row=i, column=0, padx=5, pady=2)
            var = tk.StringVar() # Variable to store input for each module
            ttk.Entry(self.marks_frame, textvariable=var, width=8).grid(row=i, column=1, padx=5, pady=2)
            self.mark_vars.append(var) # Add the variable to the list

        self.status.set(f"{count} fields created for Year {self.year_var.get()}.")

    def clear_marks(self):
        for var in self.mark_vars:
            var.set("") # Clear the value of each variable
        self.status.set("Marks cleared.") # Update status

    def add_to_summary(self):
        """Add or update the student information in the summary table"""
        name = self.name_var.get().strip()  # Get student name input
        student_id = self.id_var.get().strip() # Get student ID input
        year = int(self.year_var.get()) # Get year as integer

        # Validation - Check if the name and ID are valid
        if not name or not name.replace(" ", "").isalpha(): # Show error message if invalid
            messagebox.showerror("Error", "Name must contain only letters.")
            return
        if not student_id.isdigit(): # Ensure student ID is a valid number
            messagebox.showerror("Error", "ID must be a positive integer.") # Show error message if invalid
            return 

        marks = []
        # Validate each mark input and check if it is between 0 and 100
        for i, var in enumerate(self.mark_vars):
            try:
                m = float(var.get())  # Try converting the input to float
                if not (0 <= m <= 100): # Ensure the mark is within the valid range
                    raise ValueError
                marks.append(m)  # Add valid mark to the list
            except ValueError:
                messagebox.showerror("Error", f"Invalid mark at module {i+1}. Must be a number between 0 and 100.")
                return

        # Primary Key Check - Ensure no conflicting student ID exists
        if student_id in self.students and self.students[student_id].get_name() != name:
            messagebox.showerror("Error", f"Student ID {student_id} already exists with another name.")
            return

        # Create or Update Student
        stu = self.students.get(student_id, Student(name, student_id)) # Get or create a new student
        self.students[student_id] = stu  # Store the student in the dictionary
        stu.add_marks(year, marks) # Add the marks for the specified year

        # Compute and display the year average, grade, and remarks
        year_avg = stu.compute_year_average(year)
        grade = stu.assign_grade()
        remark = stu.remark()

        #Remove old record if exists
        for item in self.table.get_children():
            vals = self.table.item(item)["values"]
            if str(vals[1]) == str(student_id) and int(vals[2]) == year:
                self.table.delete(item)  # Remove old record
                break

        #Insert updated record
        self.table.insert("", "end", values=(name, student_id, year, f"{year_avg:.2f}", grade, remark)) # Insert new record

        #Sort table by Student ID (ascending numeric order)
        items = [(int(self.table.item(i)["values"][1]), i) for i in self.table.get_children()]
        items.sort(key=lambda x: x[0]) # Sort the records by student ID
        for index, (sid, item_id) in enumerate(items):
            self.table.move(item_id, "", index) # Reorder the rows based on the sorted order

        self.status.set(f"Student {name} (Year {year}) updated and sorted by SID.") # Update status
        self.clear_marks() # Clear marks after updating
        self.name_var.set("") # Clear student name input
        self.id_var.set("") # Clear student ID input
 
    def select_row(self, event):
        """Load student data into fields when a table row is double-clicked"""
        row_id = self.table.identify_row(event.y)  # Identify which row was clicked
        if not row_id:
            return
        data = self.table.item(row_id)["values"] # Get the data from the selected row
        name, student_id, year = data[0], data[1], int(data[2]) # Extract the values

       # Set the values in the input fields for editing
        self.name_var.set(name)
        self.id_var.set(student_id)
        self.year_var.set(year)

        # Load the marks for the selected student and year
        marks = self.students[student_id].get_years().get(year, [])
        self.module_var.set(len(marks)) # Set the number of modules
        self.create_fields() # Create the input fields based on the number of modules
        for i, m in enumerate(marks):
            self.mark_vars[i].set(str(m)) # Set each mark in the corresponding input field

        self.status.set(f"Loaded student {name} (Year {year}) for editing.") # Update status


# Run the Application
if __name__ == "__main__":
    app = GradeApp()  # Create the application instance
    app.mainloop() # Start the Tkinter event loop to run the application
``