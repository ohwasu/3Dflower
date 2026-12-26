import tkinter as tk
import time

root = tk.Tk()
canvas = tk.Canvas(root, width=600, height=600, bg="#111111")
canvas.pack()

word = "rose"
for y in range(0, 600, 12):       
    for x in range(0, 600, 8):  
        letter = word[(x // 8) % len(word)]    # วน r o s e
        canvas.create_text(x, y, text=letter, fill="#ff6496",
                        font=("Consolas", 10, "bold"), anchor="nw")
        root.update()          # โชว์ภาพตอนนี้เลย
        time.sleep(0.5)   

root.mainloop()  
