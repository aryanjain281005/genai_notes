import tkinter

abc = tkinter.Tk()

abc.geometry("400x300")
abc.title("My App")

label = tkinter.Label(
    abc,
    text="Hello Aryan",
    font=("Arial", 20)
)

label.pack()



abc.mainloop()