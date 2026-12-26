fill="#172e25", outline="")

    # Thân cây và cành
    canvas.create_line(280, 530, 275, 400, 280, 280,
                       fill="#704522", width=24,
                       smooth=True)
    branch(280, 340, 110, -2.1, 13, 4)
    branch(280, 320, 110, -1.05, 13, 4)
    branch(280, 300, 100, -1.57, 12, 4)
    branch(280, 390, 85, -2.8, 10, 3)

    # Hoa mai năm cánh
    for x, y, size, phase in flowers:
        r = size * (0.9 + 0.1*math.sin(t*.06+phase))
        for j in range(5):
            a = j*math.pi*2/5
            px = x + math.cos(a)*r*.65
            py = y + math.sin(a)*r*.65
            canvas.create_oval(px-r*.55, py-r*.8,
                               px+r*.55, py+r*.8,
                               fill="#ffd52f", outline="#f3b91d")
        canvas.create_oval(x-2, y-2, x+2, y+2,
                           fill="#e98b00", outline="")

    # Cánh hoa rơi
    for p in petals:
        p[1] += p[2]
        p[0] += math.sin(t*.03+p[4])*.8
        p[4] += .025
        if p[1] > H:
            p[1] = -10
            p[0] = random.randint(20, 540)

        canvas.create_oval(p[0], p[1],
                           p[0]+p[3], p[1]+p[3]*1.7,
                           fill="#ffd43b", outline="")

    canvas.create_text(280, 570, text="XUÂN 2027",
                       fill="#ffe6a0",
                       font=("Arial", 20, "bold"))

    root.after(40, animate)

animate()
root.mainloop()
