import turtle

# 设置画布和画笔
screen = turtle.Screen()
screen.bgcolor("white")
pen = turtle.Turtle()
pen.speed(10)
pen.pensize(2)

'''
# 绘制草帽
def draw_hat():
    pen.penup()
    pen.goto(-50, 50)
    pen.pendown()
    pen.color("brown")
    pen.begin_fill()
    for _ in range(2):
        pen.circle(50, 180)
        pen.forward(100)
    pen.end_fill()

    # 绘制帽檐
    pen.penup()
    pen.goto(-50, 0)
    pen.pendown()
    pen.color("black")
    pen.begin_fill()
    pen.circle(50, 360)
    pen.end_fill()
'''

# 绘制脸部
def draw_face():
    pen.penup()
    pen.goto(-30, 0)
    pen.pendown()
    pen.color("yellow")
    pen.begin_fill()
    pen.circle(30)
    pen.end_fill()

    # 绘制脸型
    

    # 绘制眼睛
    pen.penup()
    pen.goto(-20, 10)
    pen.pendown()
    pen.color("black")
    pen.begin_fill()
    pen.circle(5)
    pen.end_fill()

    pen.penup()
    pen.goto(0, 10)
    pen.pendown()
    pen.begin_fill()
    pen.circle(5)
    pen.end_fill()

    # 绘制嘴巴
    pen.penup()
    pen.goto(-15, -5)
    pen.pendown()
    pen.color("black")
    pen.setheading(180)
    pen.circle(10, 180)


# 绘制整体
#draw_hat()
draw_face()

# 隐藏画笔
pen.hideturtle()

# 结束
turtle.done()