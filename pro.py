from tkinter import *
import random
import string
window = Tk()
window.geometry("400x400")
window.title("Random Password Genrator") 
import string

def generate_password():
    length = int(length_entry.get())

    characters = (
        string.ascii_lowercase +
        string.ascii_uppercase +
        string.digits +
        string.punctuation
    )

    password = ""

    for i in range(length):
        password += random.choice(characters)

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)


title_label = tk.Label(
    window,
    text="Password Generator",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)
title_label.pack(pady=10)
length_label = window.Label(
    window,
    text="Enter Password Length:",
    font=("Arial", 12),
    bg="lightblue"
)
length_label.pack()
length_entry = window.Entry(window, font=("Arial", 12))
length_entry.pack(pady=5)
generate_button = window.Button(
    window,
    text="Generate Password",
    font=("Arial", 12),
    command=generate_password
)
generate_button.pack(pady=10)
password_entry = window.Entry(window, font=("Arial", 12), width=30)
password_entry.pack(pady=10)

window.mainloop()