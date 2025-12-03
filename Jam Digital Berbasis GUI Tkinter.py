import tkinter
import time

def update():
    jam = time.strftime("%H:%M:%S")
    label.config(text=jam)
    label.after(1000, update)

root = tkinter.Tk()
root.title("Jam Digital Berbasis GUI Tkinter")

label = tkinter.Label(root, font=("Arial", 40), bg="brown", fg="pink")
label.pack()

update()
root.mainloop()