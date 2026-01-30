from tkinter import *

window = Tk()
window.title("Tkinter Screen")
window.geometry("500x500")

# Label
greeting = Label(text="Hello User", fg="red", bg="black")
greeting.pack()

# Button
button = Button(text="Click me", bg="green", fg="white")
button.pack()

# Entry
entry = Entry(fg="yellow", bg="blue", width=80)
entry.pack()

# Frame
frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()

label = Label(master=frame, text="Sample Frame")
label.pack()

# Text box
textbox = Text(fg="green", bg="yellow")
textbox.pack()

window.mainloop()
