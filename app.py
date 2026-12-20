from flask import Flask, render_template, request, redirect, session
import random

app = Flask(__name__)

app.secret_key = "hangman_secret_key"

words = ["python", "java", "apple", "school", "computer"]


def new_game():
    session["word"] = random.choice(words)
    session["guessed"] = []
    session["wrong"] = 0


@app.route("/")
def home():

    if "word" not in session:
        new_game()

    word = session["word"]
    guessed = session["guessed"]

    display_word = " ".join(
        letter if letter in guessed else "_"
        for letter in word
    )

    won = all(letter in guessed for letter in word)
    lost = session["wrong"] >= 6

    return render_template(
        "index.html",
        display_word=display_word,
        wrong=session["wrong"],
        guessed=guessed,
        won=won,
        lost=lost,
        answer=word if lost else ""
    )


@app.route("/guess", methods=["POST"])
def guess():

    letter = request.form.get("letter", "").lower()

    if "word" not in session:
        new_game()

    if session["wrong"] >= 6:
        return redirect("/")

    if all(l in session["guessed"] for l in session["word"]):
        return redirect("/")

    if len(letter) == 1 and letter.isalpha():

        guessed = session["guessed"]

        if letter not in guessed:

            session["guessed"] = guessed + [letter]

            if letter not in session["word"]:
                session["wrong"] += 1

    return redirect("/")


@app.route("/restart")
def restart():

    new_game()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)