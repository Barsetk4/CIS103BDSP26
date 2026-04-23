import tkinter as tk

root = tk.Tk()
root.title("CIS103 Program Graphics")

canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

# Draw the shapes on the canvas
canvas.create_oval(50, 50, 350, 350, outline="green", width=8)
canvas.create_polygon(140, 320, 260, 320, 200, 380, fill="black", outline="black", width=3)
canvas.create_polygon(155, 325, 245, 325, 200, 370, fill="white", outline="")
canvas.create_oval(105, 120, 185, 200, fill="red", outline="", width=4)
canvas.create_oval(215, 120, 295, 200, fill="blue", outline="", width=4)
canvas.create_rectangle(135, 235, 265, 255, fill="yellow", outline="", width=3)

root.mainloop()
