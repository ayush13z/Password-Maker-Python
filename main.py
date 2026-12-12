from tkinter import *
from tkinter import messagebox
from random import choice,randint,shuffle
import pyperclip
import json



PINK = "#e2979c"
RED = "#e7305b"
YELLOW = "#9bdeac"
GREEN = "#f7f5dd"
BLACK= "#000000"

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

#Password Generator Project
import random


def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_letters = [choice(letters) for _ in range(randint(8,10))]
    password_symbols = [choice(symbols) for _ in range(randint(2,4))]
    password_numbers = [choice(numbers) for _ in range(randint(2,4))]

    password_list =  password_numbers + password_symbols + password_letters

    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email" : email,
            "password" : password,
        }
    }

    if len(website) == 0 or len(password)  ==  0:
        messagebox.askokcancel(title="Oops", message= "pura ache se password to daal le!")
    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dumps(new_data, data_file, indent=4)
        else:
            data.update(new_data)

            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("WAKER")
window.config(padx=50, pady=50,bg=BLACK)


canvas = Canvas(height= 200,  width= 200,bg=BLACK,highlightthickness=0)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100,100, image=logo_img)
canvas.grid(row=0, column= 1)
canvas.config(bg=BLACK)

#labels
website_label = Label(text="Website:",fg=RED,bg=BLACK)
website_label.grid(row=1, column=0)


email_label = Label(text="Email/Username:",fg= RED,bg=BLACK)
email_label.grid(row=2, column= 0)


password_label = Label(text="Password:",fg=RED,bg=BLACK)
password_label.grid(row=3, column=0)



#buttons
generate_password_button = Button(text="GENERATE PASSWORD",width=20,bg=BLACK,fg=RED, command=generate_password)
generate_password_button.grid(row=3, column=2)
add_button = Button(text="ADD", width=30,bg=BLACK,fg=RED,command=save)
add_button.grid(row=4, column=1)




#Entries
website_entry = Entry(width=35)
website_entry.grid(row=1, column=1, columnspan=1)
website_entry.focus()

email_entry= Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=1)
email_entry.insert(0," ")

password_entry = Entry(width=35)
password_entry.grid(row=3, column=1, columnspan=1)


window.mainloop()