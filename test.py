import time
import tkinter as tk

root = tk.Tk()
canvas = tk.Canvas(root, width=600, height=600, bg="#111111")
canvas.pack()

for y in range(0, 600, 200):
    for x in range(0, 600, 150):
        canvas.create_text(x, y, text=f"x={x}\ny={y}", fill="#ff6496",
                        font=("Consolas", 16), anchor="nw")
        root.update()          # โชว์ภาพตอนนี้เลย
        time.sleep(0.5)        # หยุดครึ่งวินาที จะได้ดูทัน

root.mainloop()