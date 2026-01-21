import tkinter as tk
import random

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("One Moment in Winter ❄ Pink Edition")
root.geometry("600x450")
root.resizable(False, False)

# ---------------- CANVAS ----------------
canvas = tk.Canvas(root, width=600, height=450, bg="#ffd6e7", highlightthickness=0)
canvas.pack()

# ---------------- TITLE ----------------
canvas.create_text(
    300, 40,
    text="One Moment in Winter",
    fill="#ff4f9a",
    font=("Comic Sans MS", 24, "bold")
)

# ---------------- SHORTER STORY TEXT ----------------
story = (
    "The winter air felt calm and soft, carrying a sweet fragrance of pink snowflakes.\n\n"
    "Snow drifted gently from the sky, each flake sparkling like a tiny gem. ❄\n\n"
    "A gentle cat watched the snow with curious eyes. 🐱\n\n"
    "Everything was peaceful, magical, and still. ✨\n\n"
    "If you touch a snowflake, you will see your future. 🎮💗\n"
    "Do you want to see your future?"
)

story_text = canvas.create_text(
    300, 280,
    text="",
    fill="#ff4f9a",
    font=("Comic Sans MS", 14),
    justify="center",
    width=500
)

char_index = 0

def type_story():
    global char_index
    if char_index <= len(story):
        canvas.itemconfig(story_text, text=story[:char_index])
        char_index += 1
        root.after(30, type_story)
    else:
        show_buttons()

# ---------------- BUTTON ACTIONS ----------------
def yes_clicked():
    canvas.itemconfig(story_text, text="✨ Touch any snowflake to see your future! ❄💗")
    for s in snowflakes:
        canvas.tag_bind(s.id, "<Button-1>", lambda e, s=s: reveal_future())

def no_clicked():
    canvas.itemconfig(story_text, text="Okay 💗 Enjoy the peaceful winter moment ❄")

# ---------------- BUTTONS ----------------
def show_buttons():
    yes_btn.place(x=170, y=380)
    no_btn.place(x=330, y=380)

yes_btn = tk.Button(
    root,
    text="YES 💕",
    font=("Comic Sans MS", 12, "bold"),
    bg="#ff85b3",
    fg="white",
    activebackground="#ff4f9a",
    bd=0,
    width=10,
    command=yes_clicked
)

no_btn = tk.Button(
    root,
    text="NO ❄",
    font=("Comic Sans MS", 12, "bold"),
    bg="#ffc1dc",
    fg="#ff4f9a",
    activebackground="#ffd6e7",
    bd=0,
    width=10,
    command=no_clicked
)

# ---------------- SNOW ----------------
class Snowflake:
    def __init__(self):
        self.x = random.randint(0, 600)
        self.y = random.randint(-450, 0)
        self.size = random.randint(3, 7)
        self.speed = random.uniform(1, 3)
        self.color = random.choice(["#ff9ecf", "#ffc1dc", "#ff85b3"])
        self.id = canvas.create_oval(
            self.x, self.y,
            self.x + self.size, self.y + self.size,
            fill=self.color, outline=""
        )

    def fall(self):
        canvas.move(self.id, 0, self.speed)
        if canvas.coords(self.id)[1] > 450:
            canvas.move(self.id, 0, -450)

# ---------------- FUTURE MESSAGES ----------------
futures = [
    "🌸 You will have a wonderful surprise soon!",
    "💗 Someone will make you smile today.",
    "❄ A peaceful winter moment is coming your way.",
    "✨ Something magical will happen!",
    "🎁 Happiness is near. Keep shining!"
]

def reveal_future():
    message = random.choice(futures)
    canvas.itemconfig(story_text, text=message)

# ---------------- CREATE SNOW ----------------
snowflakes = [Snowflake() for _ in range(50)]

# ---------------- ANIMATE SNOW ----------------
def animate_snow():
    for s in snowflakes:
        s.fall()
    root.after(30, animate_snow)

# ---------------- START ----------------
animate_snow()
type_story()
root.mainloop()