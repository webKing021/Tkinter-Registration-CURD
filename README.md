# Tkinter Registration CRUD Application

A simple Python Tkinter application for user registration with MySQL database (WAMP).

## Screenshot

![Application Screenshot](Screenshot.png)

## Features

- **Create**: Add new users with username, email, password, and country
- **Read**: View all registered users in a table
- **Update**: Edit existing user information
- **Delete**: Remove users from the database

## Requirements

- Python 3.x
- WAMP Server (MySQL)
- mysql-connector-python

## Setup Instructions

### 1. Install WAMP Server
- Download and install WAMP Server from [wampserver.com](http://www.wampserver.com/)
- Start WAMP Server (should show green icon in system tray)

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure MySQL
The application uses default WAMP MySQL settings:
- **Host**: localhost
- **User**: root
- **Password**: (empty)

If your WAMP has a different password, edit `main.py` line 19:
```python
password=''  # Change this if you have set a password
```

### 4. Run the Application
```bash
python main.py
```

The application will automatically:
- Create database `registration_db` if it doesn't exist
- Create table `users` if it doesn't exist

## How to Use

1. **Add User**: Fill all fields and click "Add"
2. **Update User**: Select a user from the table, modify fields, and click "Update"
3. **Delete User**: Select a user from the table and click "Delete"
4. **Clear Fields**: Click "Clear" to reset all input fields

## Database Structure

**Database Name**: `registration_db`

**Table Name**: `users`

| Column   | Type          | Description           |
|----------|---------------|-----------------------|
| id       | INT (PK)      | Auto-increment ID     |
| username | VARCHAR(100)  | User's username       |
| email    | VARCHAR(100)  | User's email address  |
| password | VARCHAR(100)  | User's password       |
| country  | VARCHAR(100)  | User's country        |

## Troubleshooting

### Error: "Can't connect to MySQL server"
- Make sure WAMP Server is running (green icon)
- Check if MySQL service is started in WAMP

### Error: "Access denied for user 'root'"
- Verify your MySQL password in `main.py`
- Default WAMP password is empty

## Notes

- This is a simple demonstration application
- Passwords are stored in plain text (not recommended for production)
- For production use, implement proper password hashing and validation

---

**Author**: Krutarth Raychura
