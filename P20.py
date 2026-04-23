import turtle

screen = turtle.Screen()
screen.title("Smiley Face")
screen.setup(width=500, height=500)
screen.bgcolor("#FBF9EF")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def draw_circle_at(t, x, y, radius, fill_color, outline_color, width):
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.pensize(width)
    t.fillcolor(fill_color)
    t.pencolor(outline_color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_rectangle(t, x1, y1, x2, y2, fill_color, outline_color, width):
    tx1 = x1 - 200
    ty1 = -(y1 - 200)
    tx2 = x2 - 200
    ty2 = -(y2 - 200)
    t.penup()
    t.goto(tx1, ty1)
    t.pendown()
    t.pensize(width)
    t.fillcolor(fill_color)
    t.pencolor(outline_color)
    t.begin_fill()
    for _ in range(2):
        t.goto(tx2, ty1)
        t.goto(tx2, ty2)
        t.goto(tx1, ty2)
        t.goto(tx1, ty1)
    t.end_fill()

def draw_polygon(t, points_tk, fill_color, outline_color, width):
    coords = [(p[0] - 200, -(p[1] - 200)) for p in points_tk]
    t.penup()
    t.goto(coords[0])
    t.pendown()
    t.pensize(width if width > 0 else 1)
    t.fillcolor(fill_color)
    t.pencolor(outline_color if outline_color else fill_color)
    t.begin_fill()
    for coord in coords[1:]:
        t.goto(coord)
    t.goto(coords[0])
    t.end_fill()

cx = (50 + 350) / 2 - 200 # 0
cy = -((50 + 350) / 2 - 200) # 0
radius = (350 - 50) / 2 # 150
draw_circle_at(t, cx, cy, radius, "", "green", 12)

cx = (105 + 185) / 2 - 200 # -55
cy = -((120 + 200) / 2 - 200) # 40
radius = (185 - 105) / 2 # 40
draw_circle_at(t, cx, cy, radius, "red", "black", 4)

cx = (215 + 295) / 2 - 200 # 55
cy = -((120 + 200) / 2 - 200) # 40
radius = (295 - 215) / 2 # 40
draw_circle_at(t, cx, cy, radius, "blue", "black", 4)

draw_polygon(t, [(110, 295), (290, 295), (200, 380)], "black", "black", 3)

draw_polygon(t, [(125, 300), (275, 300), (200, 370)], "#FBF9EF", "#FBF9EF", 1)

draw_rectangle(t, 125, 235, 275, 255, "", "yellow", 9)

turtle.done()
