from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn = {}

# -------------------------- CREATE FLASHCARDS ---------------------------- #
try:
    data = pandas.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("./data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")


def next_card():
    global timer, current_card
    window.after_cancel(timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(card, image=card_front_image)
    canvas.itemconfig(word, text=current_card["French"], fill="black")
    canvas.itemconfig(card_title, text="French", fill="black")
    timer = window.after(3000, func=flip_cards)


# -------------------------- FLIP CARDS ---------------------------- #

def flip_cards():
    global current_card
    canvas.itemconfig(card, image=card_back_image)
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(word, text=current_card["English"], fill="white")


# -------------------------- REMOVE KNOWN CARDS ---------------------------- #

def is_known():
    to_learn.remove(current_card)
    data = pandas.DataFrame(to_learn)
    # saves to file but without the index, so the index doesn't grow every time
    data.to_csv("data/words_to_learn.csv", index=False)
    next_card()


# -------------------------- UI SETUP ---------------------------- #

window = Tk()
window.title("Flashly")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
timer = window.after(3000, func=flip_cards)

# Canvas
canvas = Canvas(width=800, height=526)
card_front_image = PhotoImage(file="./images/card_front.png")
card_back_image = PhotoImage(file="./images/card_back.png")
card = canvas.create_image(400, 263, image=card_front_image)
# Source language
card_title = canvas.create_text(400, 150, text="Title", font=("Arial", 40, "italic"))
# Source word
word = canvas.create_text(400, 263, text="word", font=("Arial", 60, "bold"))
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(column=0, row=0, columnspan=2)

# Known button
known_image = PhotoImage(file="./images/right.png")
known_button = Button(image=known_image, highlightthickness=0, command=is_known)
known_button.grid(column=1, row=3, padx=20, pady=20)

# Unknown Button
unknown_image = PhotoImage(file="./images/wrong.png")
unknown_button = Button(image=unknown_image, highlightthickness=0, command=next_card)
unknown_button.grid(column=0, row=3, padx=20, pady=20)

next_card()


window.mainloop()
