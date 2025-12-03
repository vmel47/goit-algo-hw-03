import turtle

def koch_curve(t: turtle.Turtle, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_curve(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)  
    t.penup()
    t.goto(-size / 2, 0)
    t.pendown()

    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    window.mainloop()

def draw_snowflake(level: int):
    draw_koch_curve(level)

def ask_recursion_level():
    while True:       
        user_input = input("Enter the recursion level:")
        try:
            level = int(user_input)
            if level < 0:
                raise ValueError("Recursion level value cannot be negative")
        except ValueError:
            print("Recursion level should be an int value")
        else:
            return level

def main():
    level = ask_recursion_level()
    draw_snowflake(level)

if __name__ == "__main__":
    main()