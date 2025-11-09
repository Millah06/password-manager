from json import JSONDecodeError
from tkinter import *
from random import *
from tkinter import messagebox
import json
import pyperclip


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_generator():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v',
               'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
               'R',
               'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    symbols = ['@', '$', '!', '&', '%', '+', '?', '/', '<', '>', '}', '{', ']', '[', '|', ':', ';', '#', '-', '=']
    numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']

    letter_select = [choice(letters) for let in range(0, randint(0, 8))]
    symbol_select = [choice(symbols) for sym in range(0, randint(0, 5))]
    numbers_select = [choice(numbers) for num in range(0, randint(0, 5))]
    combined_password = letter_select + symbol_select + numbers_select
    shuffle(combined_password)
    final_password = "".join(combined_password)
    if password_entry.get() == "":
        password_entry.insert(0, final_password)
        messagebox.showinfo(title='Password Saved', message='Password generated successfully!')
        pyperclip.copy(final_password)
    else:
        messagebox.showinfo(title="Oops", message="Sorry You Have Entered a Password")


# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():
    website = website_entry.get()
    email = username_entry.get()
    password = password_entry.get()
    new_data = {
        website:
            {
                "email": email,
                "password": password,
            }
    }
    if website != "" and email != "" and password != "" and email != "example@gmail.com":
        if "@gmail.com" in email:
            try:
                with open(file="data.json", mode="r") as data_file:
                    data = json.load(data_file)
            except JSONDecodeError:
                with open(file="data.json", mode="w") as data_file:
                    json.dump(new_data, data_file, indent=4)
            except FileNotFoundError:
                with open(file="data.json", mode="w") as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:
                data.update(new_data)
                with open(file="data.json", mode="w") as data_file:
                    json.dump(data, data_file, indent=4)
            finally:
                website_entry.delete(0, END)
                username_entry.delete(0, END)
                username_entry.insert(0, "example@gmail.com")
                username_entry.config(fg="gray")
                password_entry.delete(0, END)
                website_entry.focus()
        else:
            messagebox.showinfo(title="ERROR", message="You have entered invalid email")
    else:
        messagebox.showinfo(title="WARNING", message="Make sure you haven't left any field empty")

def on_username_click(event):
    if username_entry.get() == "example@gmail.com":
        username_entry.delete(0, END)
        username_entry.config(fg="blue")
    username_entry.insert(0, "")

def on_search():
    website = website_entry.get()
    with open(file="data.json", mode="r") as data_file:
        data = json.load(data_file)
        if data[website] != '':
            password = data[website]['password']
            messagebox.showinfo(message=f'Your password is {password}')
        else:
            messagebox.showinfo(message='No website found')
        for ke in data:
            print(data[ke]['password'])



# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.config(padx=50, pady=40)
canvas = Canvas(width=200, height=200)
image = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=image)
canvas.grid(column=1, row=0)

"""Labels"""

website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
username_label = Label(text="Email/Username:")
username_label.grid(column=0, row=2)
password_label = Label(text="Password:")
password_label.grid(column=0, row=3)

"""Entries"""

website_entry = Entry(width=42)
website_entry.focus()
website_entry.grid(column=1, row=1)
username_entry = Entry(width=52, fg="gray")
username_entry.insert(0, "example@gmail.com")
username_entry.bind("<Key>", on_username_click)
#username_entry.bind("<Enter>", invalid_user)
username_entry.grid(column=1, row=2, columnspan=2)
password_entry = Entry(width=42)
password_entry.grid(column=1, row=3)

"""Buttons"""

search_button = Button(text="Search", width=7, command=on_search)
search_button.grid(column=2, row=1)
generate_button = Button(text="Generate", command=password_generator)
generate_button.grid(column=2, row=3)
add_button = Button(text="Add", width=44, command=save_password)
add_button.grid(column=1, row=4, columnspan=2)

window.mainloop()
