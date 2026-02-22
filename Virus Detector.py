# Import necessary libraries
from tkinter import *
from tkinter import messagebox

# Setup Tkinter window
root = Tk()
root.geometry("400x400")
root.title("Virus Detector")

# Function for Displaying Warning Message
# This will be called once the button is clicked
# messagebox.showwarning("Window Name", "Message to be displayed")
def msg():
    messagebox.showwarning("Scan for Virus", "Your system is infected with a virus. Please run a full scan immediately.")

# Adding Button Widget to Window
button = Button(root, text="Scan for Virus", command=msg)
button.place(x=40, y=80)

# Entering main event loop
root.mainloop()