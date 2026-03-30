from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Virus master")
root.geometry("200x200")

def msg():
    messagebox.showwarning("Alert!","Stop! Virus found")

btn = Button(root, text = "Scan for Virus", command = msg)

btn.place(x = 60, y = 90)

root.mainloop()