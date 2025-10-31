import tkinter as tk
from tkinter import messagebox
from business_layer import BusinessLayer

class LoginApp:
    """GUI Application with login and role-based access control."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("IN450 Unit 3 - Secure Data Access Application")
        self.root.geometry("600x500")
        self.bl = None
        self.create_login_screen()
        
    def create_login_screen(self):
        """Create the login interface."""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        header = tk.Label(self.root, text="IN450 Unit 3 - Secure Database Login", font=("Arial", 14, "bold"))
        header.pack(pady=15)
        
        login_frame = tk.Frame(self.root)
        login_frame.pack(pady=10)
        
        tk.Label(login_frame, text="Server:", width=12, anchor='e').grid(row=0, column=0, padx=5, pady=5)
        self.server_entry = tk.Entry(login_frame, width=30)
        self.server_entry.insert(0, "localhost")
        self.server_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(login_frame, text="Database:", width=12, anchor='e').grid(row=1, column=0, padx=5, pady=5)
        self.database_entry = tk.Entry(login_frame, width=30)
        self.database_entry.insert(0, "postgres")
        self.database_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(login_frame, text="Username:", width=12, anchor='e').grid(row=2, column=0, padx=5, pady=5)
        self.username_entry = tk.Entry(login_frame, width=30)
        self.username_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(login_frame, text="Password:", width=12, anchor='e').grid(row=3, column=0, padx=5, pady=5)
        self.password_entry = tk.Entry(login_frame, width=30, show="*")
        self.password_entry.grid(row=3, column=1, padx=5, pady=5)
        
        tk.Button(login_frame, text="Login", command=self.handle_login, width=15, bg="#4CAF50", fg="white").grid(row=4, column=0, columnspan=2, pady=15)
        
        instructions = tk.Label(self.root, text="Test Users:\nin450a / password_a (access all tables)\nin450b / password_b (access in450b only)\nin450c / password_c (access in450c only)", font=("Arial", 9), justify=tk.LEFT, fg="blue")
        instructions.pack(pady=10)
    
    def handle_login(self):
        """Validate credentials and open main application."""
        server = self.server_entry.get().strip()
        database = self.database_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not all([server, database, username, password]):
            messagebox.showerror("Error", "All fields are required.")
            return
        
        try:
            self.bl = BusinessLayer(server, database, username, password)
            if self.bl.test_connection():
                messagebox.showinfo("Success", f"Connected as {username}")
                self.create_main_screen(username)
            else:
                messagebox.showerror("Error", "Invalid credentials or connection failed.")
        except Exception as e:
            messagebox.showerror("Error", f"Login failed:\n{e}")
    
    def create_main_screen(self, username):
        """Create the main application interface after successful login."""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        header = tk.Label(self.root, text=f"IN450 Unit 3 - Logged in as: {username}", font=("Arial", 12, "bold"))
        header.pack(pady=10)
        
        self.output = tk.Text(self.root, height=18, width=70)
        self.output.pack(padx=10, pady=10)
        
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Get IN450A Count", command=self.show_count_in450a, width=18).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Show IN450B Names", command=self.show_names_in450b, width=18).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Get IN450C Count", command=self.show_count_in450c, width=18).grid(row=0, column=2, padx=5, pady=5)
        tk.Button(btn_frame, text="Logout", command=self.create_login_screen, width=15, bg="#f44336", fg="white").grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Close", command=self.root.destroy, width=15).grid(row=1, column=1, padx=5, pady=5)
    
    def show_count_in450a(self):
        """Display row count from in450a table."""
        self.output.delete("1.0", tk.END)
        try:
            count = self.bl.get_count_in450a()
            self.output.insert(tk.END, f"Success: Rows in in450a: {count}\n")
        except Exception as ex:
            self.output.insert(tk.END, f"Access Denied or Error:\n{ex}\n")
    
    def show_names_in450b(self):
        """Display first and last names from in450b table."""
        self.output.delete("1.0", tk.END)
        try:
            names = self.bl.get_names_in450b()
            if not names:
                self.output.insert(tk.END, "Success: No names found in in450b.\n")
            else:
                self.output.insert(tk.END, "Success: Names from in450b:\n")
                for first, last in names:
                    self.output.insert(tk.END, f"  {first} {last}\n")
        except Exception as ex:
            self.output.insert(tk.END, f"Access Denied or Error:\n{ex}\n")
    
    def show_count_in450c(self):
        """Display row count from in450c table."""
        self.output.delete("1.0", tk.END)
        try:
            count = self.bl.get_count_in450c()
            self.output.insert(tk.END, f"Success: Rows in in450c: {count}\n")
        except Exception as ex:
            self.output.insert(tk.END, f"Access Denied or Error:\n{ex}\n")
    
    def run(self):
        """Start the application."""
        self.root.mainloop()

if __name__ == "__main__":
    app = LoginApp()
    app.run()