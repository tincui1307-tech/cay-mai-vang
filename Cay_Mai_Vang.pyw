import tkinter as tk
import math
import random

# ==========================================
# CAY MAI VANG - XUAN 2027
# Python 3.8 compatible
# ==========================================

W = 600
H = 680

root = tk.Tk()
root.title("CAY MAI VANG - XUAN 2027")
root.geometry("600x680")
root.resizable(False, False)
root.attributes("-topmost", True)
root.configure(bg="#10251e")

canvas = tk.Canvas(
    root,
    width=W,
    height=H,
    bg="#10251e",
    highlightthickness=0
)
canvas.pack()

random.seed(2027)

# Danh sach hoa mai va canh hoa roi
flowers = []
petals = []

# ==========================================
# VE NEN TRÒI
# ==========================================

def draw_background():
    # Nen troi dem
    colors = [
        "#10251e",
        "#142b25",
        "#19372b",
        "#21432e",
        "#294b30"
    ]

    for i, color in enumerate(colors):
        y1 = i * 110
        y2 = (i + 1) * 110
        canvas.create_rectangle(
            0, y1, W, y2,
            fill=color,
            outline=color
        )

    # Mat trang
    canvas.create_oval(
        430, 55, 520, 145,
        fill="#ffe9a6",
        outline="#ffe9a6"
    )

    # Sao tren troi
    for i in range(55):
        x = random.randint(5, W - 5)
        y = random.randint(10, 250)
        size = random.choice([1, 2, 3])

        canvas.create_oval(
            x, y, x + size, y + size,
            fill="#fff1c2",
            outline=""
        )

    # Doi nui phia xa
    canvas.create_polygon(
        0, 490,
        100, 420,
        200, 475,
        330, 405,
        460, 465,
        600, 410,
        600, 680,
        0, 680,
        fill="#183a2b",
        outline=""
    )

    # Mat dat
    canvas.create_rectangle(
        0, 570, W, H,
        fill="#102a20",
        outline=""
    )


# ==========================================
# VE CANH CAY
# ==========================================

def branch(x, y, length, angle, width, depth):
    if depth <= 0:
        return

    x2 = x + math.cos(angle) * length
    y2 = y + math.sin(angle) * length

    canvas.create_line(
        x, y, x2, y2,
        fill="#704522",
        width=width,
        smooth=True,
        capstyle=tk.ROUND
    )

    # Hai nhanh nho
    spread = 0.48

    branch(
        x2, y2,
        length * 0.72,
        angle - spread,
        max(2, width * 0.68),
        depth - 1
    )

    branch(
        x2, y2,
        length * 0.72,
        angle + spread,
        max(2, width * 0.68),
        depth - 1
    )


def draw_tree():
    # Than cay chinh
    canvas.create_line(
        300, 590,
        288, 480,
        300, 370,
        300, 245,
        fill="#704522",
        width=27,
        smooth=True,
        capstyle=tk.ROUND
    )

    # Tao dang than cay
    canvas.create_line(
        292, 570,
        285, 470,
        296, 360,
        fill="#98612e",
        width=5,
        smooth=True
    )

    # Cac canh lon
    branch(300, 390, 145, -2.45, 17, 4)
    branch(300, 350, 155, -0.75, 17, 4)
    branch(300, 310, 125, -1.75, 14, 4)
    branch(292, 445, 115, -2.85, 12, 3)
    branch(300, 430, 110, -0.25, 12, 3)
    branch(300, 275, 90, -1.35, 10, 3)

    # U cay
    canvas.create_oval(
        240, 565, 360, 600,
        fill="#76502c",
        outline=""
    )


# ==========================================
# TAO HOA MAI
# ==========================================

def create_flowers():
    flowers.clear()

    # Phan tan hoa quanh cac canh
    for i in range(105):
        x = random.randint(75, 525)
        y = random.randint(125, 440)

        # Tao dang tan cay hinh tron
        dx = (x - 300) / 235
        dy = (y - 285) / 185

        if dx * dx + dy * dy <= 1:
            size = random.randint(5, 10)
            phase = random.random() * math.pi * 2
            flowers.append((x, y, size, phase))


def draw_flower(x, y, size, phase, t):
    # Hoa rung nhe
    pulse = 1 + 0.08 * math.sin(t * 0.06 + phase)
    r = size * pulse

    for j in range(5):
        angle = j * math.pi * 2 / 5

        px = x + math.cos(angle) * r * 0.62
        py = y + math.sin(angle) * r * 0.62

        canvas.create_oval(
            px - r * 0.55,
            py - r * 0.78,
            px + r * 0.55,
            py + r * 0.78,
            fill="#ffd52f",
            outline="#f3b91d",
            width=1,
            tags="moving"
        )

    # Nhi hoa
    canvas.create_oval(
        x - 2.5, y - 2.5,
        x + 2.5, y + 2.5,
        fill="#e98b00",
        outline="",
        tags="moving"
    )


# ==========================================
# CANH HOA ROI
# ==========================================

def create_petals():
    petals.clear()

    for i in range(35):
        petals.append([
            random.randint(20, W - 20),
            random.randint(0, H),
            random.uniform(1.0, 2.5),
            random.randint(4, 8),
            random.random() * 6.28
        ])


def draw_petals(t):
    for p in petals:
        p[1] += p[2]
        p[0] += math.sin(t * 0.03 + p[4]) * 0.8
        p[4] += 0.035

        if p[1] > H:
            p[1] = -10
            p[0] = random.randint(20, W - 20)

        canvas.create_oval(
            p[0],
            p[1],
            p[0] + p[3],
            p[1] + p[3] * 1.5,
            fill="#ffd43b",
            outline="",
            tags="moving"
        )


# ==========================================
# CHU XUAN 2027
# ==========================================

def draw_title():
    canvas.create_text(
        300, 625,
        text="CHUC MUNG NAM MOI",
        fill="#fff0bd",
        font=("Arial", 13, "bold")
    )

    canvas.create_text(
        300, 650,
        text="XUAN 2027",
        fill="#ffd52f",
        font=("Arial", 23, "bold")
    )


# ==========================================
# HOAT ANH
# ==========================================

t = 0


def animate():
    global t

    t += 1

    canvas.delete("moving")

    # Ve hoa mai
    for x, y, size, phase in flowers:
        draw_flower(x, y, size, phase, t)

    # Ve canh hoa roi
    draw_petals(t)

    root.after(40, animate)


# ==========================================
# KHOI DONG CHUONG TRINH
# ==========================================

draw_background()
draw_tree()
create_flowers()
create_petals()
draw_title()

animate()

root.mainloop()
