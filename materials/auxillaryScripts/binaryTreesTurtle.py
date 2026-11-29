import tkinter as tk
import turtle


def expand_lsystem(axiom: str, rules: dict[str, str], iterations: int) -> str:
    current = axiom
    for _ in range(iterations):
        current = "".join(rules.get(ch, ch) for ch in current)
    return current


def draw_tree(
    t: turtle.RawTurtle,
    commands: str,
    step_len: float,
    angle: float,
    start_pos: tuple[float, float],
    start_heading: float,
) -> None:
    stack: list[tuple[tuple[float, float], float]] = []

    t.penup()
    t.goto(start_pos)
    t.setheading(start_heading)
    t.pendown()

    for ch in commands:
        if ch == "1":
            t.pencolor("#3b2f2f")
            t.pensize(2)
            t.forward(step_len)
        elif ch == "0":
            t.pencolor("#3b2f2f")
            t.pensize(2)
            t.forward(step_len)
            # Small leaf marker at the end of a '0' segment
            saved_pos = t.pos()
            saved_heading = t.heading()
            t.pencolor("#2e7d32")
            t.dot(max(4.0, step_len * 0.45))
            t.penup()
            t.goto(saved_pos)
            t.setheading(saved_heading)
            t.pendown()
        elif ch == "[":
            stack.append((t.pos(), t.heading()))
            t.left(angle)
        elif ch == "]":
            if stack:
                pos, heading = stack.pop()
                t.penup()
                t.goto(pos)
                t.setheading(heading)
                t.pendown()
            t.right(angle)


def main() -> None:
    axiom = "0"
    rules = {
        "1": "11",
        "0": "1[0]0",
    }
    angle = 45.0

    root = tk.Tk()
    root.title("L-System Binary Tree (Iterations 0–3)")

    canvas = tk.Canvas(root, width=1040, height=420, bg="white")
    canvas.pack()

    screen = turtle.TurtleScreen(canvas)
    screen.tracer(0, 0)

    pen = turtle.RawTurtle(screen)
    pen.hideturtle()
    pen.speed(0)

    # Place individual trees apart
    configs = [
        (0, (-390.0, -140.0), 36.0),
        (1, (-140.0, -140.0), 26.0),
        (2, (120.0, -140.0), 16.0),
        (3, (360.0, -140.0), 9.0),
    ]

    for iteration, base_pos, step in configs:
        seq = expand_lsystem(axiom, rules, iteration)
        draw_tree(
            t=pen,
            commands=seq,
            step_len=step,
            angle=angle,
            start_pos=base_pos,
            start_heading=90.0,  # Straight up
        )

        # Label each tree with its iteration index
        pen.penup()
        pen.goto(base_pos[0], base_pos[1] - 28)
        pen.pencolor("#222222")
        pen.write(f"n = {iteration}", align="center", font=("Arial", 11, "bold"))

    screen.update()
    root.mainloop()


if __name__ == "__main__":
    main()