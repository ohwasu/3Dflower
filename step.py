import tkinter as tk
import math

root = tk.Tk()
canvas = tk.Canvas(root, width=600, height=600, bg="#111111")
canvas.pack()

art = [
    "....rrr....",
    ".rr.rrr.rr.",
    "rrrrrrrrrrr",
    "rrrryyyrrrr",
    ".rrryyyrrr.",
    "rrrryyyrrrr",
    "rrrrrrrrrrr", 
    ".rr.rrr.rr.",
    "....rrr....",
    ".....g.....",
    ".gg..g..gg.",
    "..ggggggg..",
    ".....g.....",
    ".....g....."
]

color = {"r": "#ff6496", "y": "#ffc828", "g": "#5cb860"}
dots = []

for row in range(0,14):
    for col in range(0,11):
        ch = art[row][col]
        if ch != "." :
            dx = (col - 5) * 40
            y = 40 + row * 40
            t = canvas.create_text(300+dx,y,text=ch,fill=color[ch],
                            font=("Consolas",24,"bold"))
            dots.append((t, dx, y, ch))

le = 0
angle = 0

def shade(hex_color, k):                 # k = 1 สว่างเต็ม, k = 0.4 มืด
    r = int(int(hex_color[1:3], 16) * k)     # แดง
    g = int(int(hex_color[3:5], 16) * k)     # เขียว
    b = int(int(hex_color[5:7], 16) * k)     # น้ำเงิน
    return f"#{r:02x}{g:02x}{b:02x}"         # ประกอบกลับเป็น hex

def update():
    global angle
    angle = angle + 0.05
    for t, dx, y, ch in dots:
        z = dx * math.sin(angle)               # ใกล้-ไกล: -200 ถึง 200
        scale = 1 + z / 800                    # ขนาด: 0.75 ถึง 1.25 เท่า
        k = 0.7 + z / 200 * 0.3                # ความสว่าง: 0.4 ถึง 1

        x = 300 + dx * math.cos(angle) * scale
        new_y = 300 + (y - 300) * scale        # ใกล้ = กางออก, ไกล = หดเข้า
        canvas.coords(t, x, new_y)
        canvas.itemconfig(t, fill=shade(color[ch], k),
                          font=("Consolas", int(24 * scale), "bold"))
    root.after(33, update)
update()
root.mainloop()