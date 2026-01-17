from tkinter import*
root = Tk()
root.title("number pad")
root.geometry("400x300")
frame = Frame(master=root, height= 200, width= 300, bg="lightblue")
nums = [[9,8,7],[6,5,4],[3,2,1],["#",0,"*"]]
for i in range(4):
    root.columnconfigure(i, weight=1)
    root.rowconfigure(i, weight=1,minsize=50)
    for j in range(0,3):
             frame = Frame(master=root,relief=SUNKEN,
                           borderwidth=1)
             frame.grid(row=i, column=j)
             label = Label(master=frame, text=nums[i][j])
             label.pack(padx=3, pady=3)
root.mainloop()
