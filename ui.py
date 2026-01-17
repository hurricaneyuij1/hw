from tkinter import *

window = Tk()
window.title("sample frame")
window.geometry("400x300")
f1 = Frame(master=window)
f1.pack()
btn = Button(master=f1, text="Click Me",fg ="red")
btn.pack()
f2 = Frame(master=window, bg="yellow", width=200, height=100)
f2.pack()
window.mainloop()