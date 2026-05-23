import tkinter as tk
import math
import random

WIDTH, HEIGHT = 800, 600
root = tk.Tk()
root.title("Autonomous 3D Matrix Spin")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

num_points = random.randint(30, 80)

points = []
for _ in range(num_points):
    x = random.randint(-200, 200)
    y = random.randint(-200, 200)
    z = random.randint(-200, 200)
    points.append([x, y, z])

speed_x = random.uniform(0.005, 0.025) * random.choice([-1, 1])
speed_y = random.uniform(0.005, 0.025) * random.choice([-1, 1])
speed_z = random.uniform(0.005, 0.025) * random.choice([-1, 1])

angle_x, angle_y, angle_z = 0, 0, 0


def draw():
    global angle_x, angle_y, angle_z
    canvas.delete("all")

    rotated_points = []

    for x, y, z in points:
        rad_x = angle_x
        y1 = y * math.cos(rad_x) - z * math.sin(rad_x)
        z1 = y * math.sin(rad_x) + z * math.cos(rad_x)

        rad_y = angle_y
        x2 = x * math.cos(rad_y) - z1 * math.sin(rad_y)
        z2 = x * math.sin(rad_y) + z1 * math.cos(rad_y)

        rad_z = angle_z
        x3 = x2 * math.cos(rad_z) - y1 * math.sin(rad_z)
        y3 = x2 * math.sin(rad_z) + y1 * math.cos(rad_z)

        screen_x = int(x3 + WIDTH / 2)
        screen_y = int(y3 + HEIGHT / 2)
        rotated_points.append((screen_x, screen_y))

    for i in range(len(rotated_points)):
        p1 = rotated_points[i]
        p2 = rotated_points[(i + 1) % len(rotated_points)]
        p3 = rotated_points[(i + len(rotated_points) // 3) % len(rotated_points)]

        canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill="#00ffcc", width=1)
        canvas.create_line(p1[0], p1[1], p3[0], p3[1], fill="#330066", width=1)
        canvas.create_oval(p1[0] - 3, p1[1] - 3, p1[0] + 3, p1[1] + 3, fill="white", outline="")

    angle_x += speed_x
    angle_y += speed_y
    angle_z += speed_z

    root.after(16, draw)


draw()
root.mainloop()
