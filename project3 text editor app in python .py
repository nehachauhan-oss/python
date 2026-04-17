# Import tkinter module for creating GUI applications
import tkinter as tk
from tkinter import filedialog,messagebox 

# Main window code 
root = tk.Tk()
root.title("Simple Text Editor ")
root.geometry("800x600")

# Create text area 
text = tk.Text(
    root,
    wrap = tk.WORD,
    font = ("Helvetica",12)
)

# Make text area fill in the entire window 
text.pack(expand = True, fill=tk.BOTH)

# Function to create new file (clear all text )
def new_file():
    text.delete(1.0,tk.END)

# Functions to open an existing  text file 
def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension = ".txt",
        filetypes = [("TextFiles","*.txt")]
    )
    if file_path:
        with open(file_path,"r") as file:
            text.delete (1.0,tk.END)
            text.insert(tk.END,file.read())
            messagebox.showinfo("Info","File saved succesfully!")

# Function for save file
def save_file():
    file_path = filedialog.asksavefilename(
        defaultextension =".txt",
        filetypes =[("TextFiles","*.txt")]
    )
    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0, tk.END))

            messagebox.showinfo("Info","File saved succesfully")

# Create menu bar
menu = tk.Menu(root)
root.config(menu = menu)
file_menu = tk.Menu(menu)

# New , open file, save, exit

# add file menu to menubar
menu.add_cascade(label = "File",menu = file_menu)
file_menu.add_command(label = "New",command = new_file)
file_menu.add_command(label ="Open",command =open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label = "Exit",command=root.quit)

# Starts and keeps the window open
root.mainloop()


