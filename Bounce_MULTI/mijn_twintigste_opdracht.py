#---------------------------------------------------------Introductie

print("=" * 23)
print("|| Dit is project 20 ||")
print("=" * 23)

#---------------------------------------------------------Aanmelding

from tkinter import *
from PIL import Image, ImageTk

#----------------Game

def Start():

    root = Tk()
    root.title("_Bounch_MULTI_")

    WIDTH = 1000
    HEIGHT = 650

    canvas = Canvas(root, width=WIDTH, height=HEIGHT)
    canvas.pack()

#----------------background

    image = Image.open("background.jpg")
    image = image.resize((WIDTH, HEIGHT))

    bg = ImageTk.PhotoImage(image)

    canvas.create_image(0, 0, image=bg, anchor=NW)

    canvas.bg = bg

#----------------Paddles

    PADDLE_WIDTH = 15
    PADDLE_HEIGHT = 100

#player 1
    paddle1 = canvas.create_rectangle(
        20,
        275,
        35,
        375,
        fill="red",
        outline=""
    )

#player 2
    paddle2 = canvas.create_rectangle(
        965,
        275,
        980,
        375,
        fill="red",
        outline=""
    )

#----------------bal

    BALL_SIZE = 20

    ball = canvas.create_oval(
        490,
        315,
        510,
        335,
        fill="brown",
        outline=""
    )

#----------------snelheid

    dx = 7
    dy = 6
    
    score = 0
    
    paddle1_dy = 0
    paddle2_dy = 0
    
#----------------score txt
    
    score_text = canvas.create_text(
    WIDTH // 2,
    40,
    text="Score: 0",
    font=("Arial", 30),
    fill="blue"
)
    
    


#----------------besturing

    def move_paddle(event):
        nonlocal paddle1_dy, paddle2_dy

#Player 1
        if event.keysym == "z":
            paddle1_dy = -8

        elif event.keysym == "s":
            paddle1_dy = 8


#Player 2
        elif event.keysym == "Up":
            paddle2_dy = -8

        elif event.keysym == "Down":
            paddle2_dy = 8

    def stop_paddle(event):
        nonlocal paddle1_dy, paddle2_dy

#Player 1
        if event.keysym in ["z", "s"]:
            paddle1_dy = 0

#Player 2
        if event.keysym in ["Up", "Down"]:
            paddle2_dy = 0

#----------------Gameloop

    def bounce():
        nonlocal dx, dy, score

        canvas.move(ball, dx, dy)

        pos = canvas.coords(ball)

        paddle1_pos = canvas.coords(paddle1)
        paddle2_pos = canvas.coords(paddle2)

#----------------BOVEN ONDER MUUR

        if pos[1] <= 0 or pos[3] >= HEIGHT:
            dy = -dy

#----------------player 2 score

        if pos[0] <= 0:
            canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2,
                text="PLAYER 2 WINS",
                font=("Arial", 30),
                fill="white"
            )
            return

#----------------player 1 score

        if pos[2] >= WIDTH:
            canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2,
                text="PLAYER 1 WINS",
                font=("Arial", 30),
                fill="white"
            )
            return

#----------------COLLISION PLAYER 1

        if (
            pos[0] <= paddle1_pos[2]
            and pos[3] >= paddle1_pos[1]
            and pos[1] <= paddle1_pos[3]
        ):
            dx = abs(dx)
            
            score += 1

            canvas.itemconfig(
                score_text,
                text=f"Score: {score}"
)
            

#----------------COLLISION PLAYER 2

        if (
            pos[2] >= paddle2_pos[0]
            and pos[3] >= paddle2_pos[1]
            and pos[1] <= paddle2_pos[3]
        ):
            dx = -abs(dx)
            
            score += 1
            
            canvas.itemconfig(
                score_text,
                text=f"Score: {score}"
)

#----------------beweging paddles

        canvas.move(paddle1, 0, paddle1_dy)
        canvas.move(paddle2, 0, paddle2_dy)

#----------------limiet player 1

        p1 = canvas.coords(paddle1)

        if p1[1] < 0:
            canvas.coords(paddle1, 20, 0, 35, 100)

        if p1[3] > HEIGHT:
            canvas.coords(
                paddle1,
                20,
                HEIGHT - 100,
                35,
                HEIGHT
            )

#----------------limiet player 2

        p2 = canvas.coords(paddle2)

        if p2[1] < 0:
            canvas.coords(paddle2, 965, 0, 980, 100)

        if p2[3] > HEIGHT:
            canvas.coords(
                paddle2,
                965,
                HEIGHT - 100,
                980,
                HEIGHT
            )

        root.after(8, bounce)

#----------------controls 

    root.bind("<KeyPress>", move_paddle)
    root.bind("<KeyRelease>", stop_paddle)

#----------------start

    bounce()

    root.mainloop()


Start()