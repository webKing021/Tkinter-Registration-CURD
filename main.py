import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error

class RegistrationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Registration CRUD - MySQL")
        self.root.geometry("800x500")
        
        # Database connection
        self.connection = None
        self.create_database_and_table()
        
        # Create UI
        self.create_widgets()
        self.load_data()
    
    def create_database_and_table(self):
        """Create database and table if not exists"""
        try:
            # Connect to MySQL server
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password=''  # Default WAMP password is empty
            )
            
            if self.connection.is_connected():
                cursor = self.connection.cursor()
                
                # Create database
                cursor.execute("CREATE DATABASE IF NOT EXISTS registration_db")
                cursor.execute("USE registration_db")
                
                # Create table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        username VARCHAR(100) NOT NULL,
                        email VARCHAR(100) NOT NULL,
                        password VARCHAR(100) NOT NULL,
                        country VARCHAR(100) NOT NULL
                    )
                """)
                
                self.connection.commit()
                cursor.close()
                
        except Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
    
    def create_widgets(self):
        """Create UI components"""
        # Title
        title = tk.Label(self.root, text="User Registration CRUD", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Input Frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)
        
        # Username
        tk.Label(input_frame, text="Username:", width=10).grid(row=0, column=0, padx=5, pady=5)
        self.username_entry = tk.Entry(input_frame, width=30)
        self.username_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # Email
        tk.Label(input_frame, text="Email:", width=10).grid(row=1, column=0, padx=5, pady=5)
        self.email_entry = tk.Entry(input_frame, width=30)
        self.email_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Password
        tk.Label(input_frame, text="Password:", width=10).grid(row=2, column=0, padx=5, pady=5)
        self.password_entry = tk.Entry(input_frame, width=30, show="*")
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)
        
        # Country
        tk.Label(input_frame, text="Country:", width=10).grid(row=3, column=0, padx=5, pady=5)
        self.country_entry = tk.Entry(input_frame, width=30)
        self.country_entry.grid(row=3, column=1, padx=5, pady=5)
        
        # Buttons Frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Add", width=10, command=self.add_user).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Update", width=10, command=self.update_user).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Delete", width=10, command=self.delete_user).grid(row=0, column=2, padx=5)
        tk.Button(button_frame, text="Clear", width=10, command=self.clear_fields).grid(row=0, column=3, padx=5)
        
        # Treeview Frame
        tree_frame = tk.Frame(self.root)
        tree_frame.pack(pady=10, fill=tk.BOTH, expand=True, padx=10)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.tree = ttk.Treeview(tree_frame, yscrollcommand=scrollbar.set, selectmode='browse')
        self.tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tree.yview)
        
        # Define columns
        self.tree['columns'] = ('ID', 'Username', 'Email', 'Password', 'Country')
        self.tree.column('#0', width=0, stretch=tk.NO)
        self.tree.column('ID', anchor=tk.W, width=50)
        self.tree.column('Username', anchor=tk.W, width=150)
        self.tree.column('Email', anchor=tk.W, width=200)
        self.tree.column('Password', anchor=tk.W, width=150)
        self.tree.column('Country', anchor=tk.W, width=150)
        
        # Create headings
        self.tree.heading('#0', text='', anchor=tk.W)
        self.tree.heading('ID', text='ID', anchor=tk.W)
        self.tree.heading('Username', text='Username', anchor=tk.W)
        self.tree.heading('Email', text='Email', anchor=tk.W)
        self.tree.heading('Password', text='Password', anchor=tk.W)
        self.tree.heading('Country', text='Country', anchor=tk.W)
        
        # Bind selection
        self.tree.bind('<ButtonRelease-1>', self.select_record)
    
    def add_user(self):
        """Add new user to database"""
        username = self.username_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()
        country = self.country_entry.get()
        
        if not username or not email or not password or not country:
            messagebox.showwarning("Input Error", "Please fill all fields")
            return
        
        try:
            cursor = self.connection.cursor()
            cursor.execute("USE registration_db")
            query = "INSERT INTO users (username, email, password, country) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (username, email, password, country))
            self.connection.commit()
            cursor.close()
            
            messagebox.showinfo("Success", "User added successfully")
            self.clear_fields()
            self.load_data()
            
        except Error as e:
            messagebox.showerror("Error", f"Error: {e}")
    
    def update_user(self):
        """Update selected user"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a user to update")
            return
        
        username = self.username_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()
        country = self.country_entry.get()
        
        if not username or not email or not password or not country:
            messagebox.showwarning("Input Error", "Please fill all fields")
            return
        
        try:
            item = self.tree.item(selected)
            user_id = item['values'][0]
            
            cursor = self.connection.cursor()
            cursor.execute("USE registration_db")
            query = "UPDATE users SET username=%s, email=%s, password=%s, country=%s WHERE id=%s"
            cursor.execute(query, (username, email, password, country, user_id))
            self.connection.commit()
            cursor.close()
            
            messagebox.showinfo("Success", "User updated successfully")
            self.clear_fields()
            self.load_data()
            
        except Error as e:
            messagebox.showerror("Error", f"Error: {e}")
    
    def delete_user(self):
        """Delete selected user"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a user to delete")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this user?")
        if not confirm:
            return
        
        try:
            item = self.tree.item(selected)
            user_id = item['values'][0]
            
            cursor = self.connection.cursor()
            cursor.execute("USE registration_db")
            query = "DELETE FROM users WHERE id=%s"
            cursor.execute(query, (user_id,))
            self.connection.commit()
            cursor.close()
            
            messagebox.showinfo("Success", "User deleted successfully")
            self.clear_fields()
            self.load_data()
            
        except Error as e:
            messagebox.showerror("Error", f"Error: {e}")
    
    def load_data(self):
        """Load data from database to treeview"""
        # Clear treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            cursor = self.connection.cursor()
            cursor.execute("USE registration_db")
            cursor.execute("SELECT * FROM users")
            rows = cursor.fetchall()
            
            for row in rows:
                self.tree.insert('', tk.END, values=row)
            
            cursor.close()
            
        except Error as e:
            messagebox.showerror("Error", f"Error: {e}")
    
    def select_record(self, event):
        """Fill fields when a record is selected"""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected)
            values = item['values']
            
            self.clear_fields()
            self.username_entry.insert(0, values[1])
            self.email_entry.insert(0, values[2])
            self.password_entry.insert(0, values[3])
            self.country_entry.insert(0, values[4])
    
    def clear_fields(self):
        """Clear all input fields"""
        self.username_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.country_entry.delete(0, tk.END)
    
    def __del__(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = RegistrationApp(root)
    root.mainloop()
