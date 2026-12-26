import tkinter as tk
import math
import random

# ==========================================
# CAY MAI VANG - XUAN 2027
# DESKTOP PET - PYTHON 3.8
# ==========================================

W = 600
H = 680
TRANSPARENT = "#ff00ff"

root = tk.Tk()
root.title("CAY MAI VANG - XUAN 2027")

# An vien cua so
root.overrideredirect(True)
root.attributes("-topmost", True)

# Tao nen trong suot tren Windows
root.configure(bg=TRANSPARENT)

try:
    root.wm_attributes("-transparentcolor", TRANSPARENT)
except tk.TclError:
    pass

# Vi tri ban dau: goc duoi ben phai man hinh
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()

root.geometry(
    f"{W}x{H}+{screen_w-W-35}+{screen_h-H-70}"
)

# ==========================================
# CANVAS
# ==========================================

canvas = tk.Canvas(
    root,
    width=W,
    height=H,
    bg=TRANSPARENT,
    highlightthickness=0,
    bd=0
)
canvas.pack()

# ==========================================
# KÉO THA CAY MAI
# ==========================================

drag_data = {"x": 0, "y": 0}


def start_drag(event):
    drag_data["x"] = event.x_root - root.winfo_x()
    drag_data["y"] = event.y_root - root.winfo_y()


def drag_window(event):
    x = event.x_root - drag_data["x"]
    y = event.y_root - drag_data["y"]
    root.geometry(f"+{x}+{y}")


# ==========================================
# MENU CHUOT PHAI
# ==========================================

def show_menu(event):
    menu = tk.Menu(root, tearoff=0)
    menu.add_command(
        label="Thoat cay mai",
        command=root.destroy
    )

    try:
        menu.tk_popup(event.x_root, event.y_root)
    finally:
        menu.grab_release()


canvas.bind("<Button-1>", start_drag)
canvas.bind("<B1-Motion>", drag_window)
canvas.bind("<Button-3>", show_menu)

root.bind("<Escape>", lambda event: root.destroy())

# ==========================================
# DU LIEU HOA MAI VA CANH HOA ROI
# ==========================================

random.seed(2027)

flowers = []
petals = []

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

    for i in range(105):
        x = random.randint(75, 525)
        y = random.randint(125, 440)

        dx = (x - 300) / 235
        dy = (y - 285) / 185

        if dx * dx + dy * dy <= 1:
            size = random.randint(5, 10)
            phase = random.random() * math.pi * 2
            flowers.append((x, y, size, phase))


def draw_flower(x, y, size, phase, t):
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

draw_tree()
create_flowers()
create_petals()
draw_title()

animate()

root.mainloop()

# ==========================================
# HOAT ANH
# ==========================================
    

    # Tao dang than cay
