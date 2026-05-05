import sqlite3
import tkinter as tk

db = "../database/database.db"

# create database tables
connection = sqlite3.connect(db)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Resources (
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Reservations (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    resource_id INTEGER,
    date TEXT
)
""")

connection.commit()
connection.close()


def show_bookings():
    connection = sqlite3.connect(db)
    cursor = connection.cursor()

    cursor.execute("""
    SELECT Reservations.id, Users.name, Users.email, Resources.name, Reservations.date
    FROM Reservations
    JOIN Users ON Reservations.user_id = Users.id
    JOIN Resources ON Reservations.resource_id = Resources.id
    """)

    bookings = cursor.fetchall()
    connection.close()

    result_box.delete("1.0", tk.END)

    for booking in bookings:
        result_box.insert(tk.END, str(booking) + "\n")


def add_booking():
    name = name_input.get()
    email = email_input.get()
    resource = resource_input.get()
    date = date_input.get()

    connection = sqlite3.connect(db)
    cursor = connection.cursor()

    cursor.execute("INSERT INTO Users (name, email) VALUES (?, ?)", (name, email))
    user_id = cursor.lastrowid

    cursor.execute("INSERT INTO Resources (name) VALUES (?)", (resource,))
    resource_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO Reservations (user_id, resource_id, date) VALUES (?, ?, ?)",
        (user_id, resource_id, date)
    )

    connection.commit()
    connection.close()

    name_input.delete(0, tk.END)
    email_input.delete(0, tk.END)
    resource_input.delete(0, tk.END)
    date_input.delete(0, tk.END)

    show_bookings()


def update_booking():
    booking_id = booking_id_input.get()
    new_date = date_input.get()

    connection = sqlite3.connect(db)
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE Reservations SET date = ? WHERE id = ?",
        (new_date, booking_id)
    )

    connection.commit()
    connection.close()

    booking_id_input.delete(0, tk.END)
    date_input.delete(0, tk.END)

    show_bookings()


def delete_booking():
    booking_id = booking_id_input.get()

    connection = sqlite3.connect(db)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM Reservations WHERE id = ?", (booking_id,))

    connection.commit()
    connection.close()

    booking_id_input.delete(0, tk.END)

    show_bookings()


# GUI window
window = tk.Tk()
window.title("Booking System")
window.geometry("650x600")

tk.Label(window, text="Booking System", font=("Arial", 18)).pack(pady=10)

tk.Label(window, text="Name").pack()
name_input = tk.Entry(window)
name_input.pack()

tk.Label(window, text="Email").pack()
email_input = tk.Entry(window)
email_input.pack()

tk.Label(window, text="Resource / Room").pack()
resource_input = tk.Entry(window)
resource_input.pack()

tk.Label(window, text="Date").pack()
date_input = tk.Entry(window)
date_input.pack()

tk.Label(window, text="Booking ID for update or delete").pack()
booking_id_input = tk.Entry(window)
booking_id_input.pack()

tk.Button(window, text="Add Booking", command=add_booking).pack(pady=5)
tk.Button(window, text="Show Bookings", command=show_bookings).pack(pady=5)
tk.Button(window, text="Update Date", command=update_booking).pack(pady=5)
tk.Button(window, text="Delete Booking", command=delete_booking).pack(pady=5)

result_box = tk.Text(window, height=15, width=75)
result_box.pack(pady=10)

window.mainloop()