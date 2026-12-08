# ---------------------------------------------------------
# The Virtual Art Gallery Auction House - web version (v03)
# ---------------------------------------------------------
# HTML  = the rooms of the gallery (index.html)
# CSS   = light, colours and frames (style.css)
# Python = the rules of the game (this file)
#
# There is no while loop and no input() here.
# The browser waits for clicks and calls our functions
# (the ones marked with @when).

import random
from pyscript import document, when

# --- Lesson 1: Variables ---
ARTWORKS = [
    {"title": "Colors that tell stories", "price": 200},
    {"title": "Calm forms and clean lines", "price": 150},
    {"title": "Small details, new perspectives", "price": 120},
]
COMMISSION_PRICE = 75
START_BALANCE = 500

name = ""
balance = START_BALANCE
collection = []          # everything the collector owns
sold = []                # numbers of the artworks that are sold
current_art = 0          # which artwork is open in the auction dialog
print_style = "classic"


# --- Small helper functions for the page ---
def get(selector):
    return document.querySelector(selector)


def show(selector):
    get(selector).classList.remove("hidden")


def hide(selector):
    get(selector).classList.add("hidden")


def toast(text):
    box = get("#toast")
    box.innerText = text
    box.classList.remove("show")
    box.offsetWidth            # restarts the CSS animation
    box.classList.add("show")


def update_status():
    get("#balance").innerText = "€" + str(balance)
    get("#owned").innerText = str(len(collection))


def can_still_buy():
    # Is there anything left the collector can afford?
    if balance >= COMMISSION_PRICE:
        return True
    for number in range(len(ARTWORKS)):
        if number not in sold and balance >= ARTWORKS[number]["price"]:
            return True
    return False


def check_game_over():
    if not can_still_buy():
        end_game()


# --- Lesson 3: a loop builds the text-art ---
def make_print(style):
    lines = []
    for x in range(4):
        if style == "classic":
            lines.append(" * * * * * * * * ")
        elif style == "modern":
            lines.append(" / \\ / \\ / \\ / \\ ")
    if style == "blank":
        lines.append(" [ Blank Canvas ] ")
    return "\n".join(lines)


def add_to_collection(title, kind, content):
    # Builds a small framed picture in the "Your collection" area
    area = get("#collection")
    empty = area.querySelector(".empty")
    if empty:
        empty.remove()

    item = document.createElement("figure")
    item.className = "owned-item"
    frame = document.createElement("div")
    frame.className = "frame frame-mini"

    if kind == "painting":
        canvas = document.createElement("div")
        canvas.className = "canvas " + content
        frame.appendChild(canvas)
    else:
        text = document.createElement("pre")
        text.className = "text-art"
        text.innerText = content
        frame.appendChild(text)

    caption = document.createElement("figcaption")
    caption.innerText = title
    item.appendChild(frame)
    item.appendChild(caption)
    area.appendChild(item)


# --- Entrance ---
@when("click", "#enter-btn")
def enter_gallery(event):
    global name
    name = get("#name-input").value.strip()
    if name == "":
        toast("Please tell us your name first.")
        return
    get("#collector-name").innerText = name
    hide("#entrance")
    toast("Welcome to the Grand Python Art Gallery, " + name + "!")


# --- Lesson 2: Decision tree in the auction room ---
@when("click", ".artwork")
def open_auction(event):
    global current_art
    current_art = int(event.currentTarget.dataset.art)
    art = ARTWORKS[current_art]

    if current_art in sold:
        toast("This work is already in your collection.")
        return

    get("#auction-title").innerText = art["title"]
    get("#auction-price").innerText = "€" + str(art["price"])
    get("#auction-canvas").className = "canvas painting-" + str(current_art)
    get("#bid-input").value = str(art["price"])
    get("#auction-result").innerText = ""
    get("#auction-result").className = "result"
    show("#auction")


@when("click", "#close-auction")
def close_auction(event):
    hide("#auction")
    check_game_over()


@when("click", "#bid-btn")
def place_bid(event):
    global balance
    art = ARTWORKS[current_art]
    result = get("#auction-result")

    try:
        pay = float(get("#bid-input").value)
    except ValueError:
        result.innerText = "Please enter a number."
        return

    if pay < art["price"]:
        result.innerText = "Bid rejected! Too low."
        result.className = "result bad"
    elif pay > balance:
        result.innerText = "Bid rejected! Not enough money."
        result.className = "result bad"
    else:
        rival_pay = random.randint(1, 500)
        if pay > rival_pay:
            balance = balance - int(pay)
            sold.append(current_art)
            collection.append(art["title"])
            add_to_collection(art["title"], "painting", "painting-" + str(current_art))
            get(".artwork[data-art='" + str(current_art) + "']").classList.add("is-sold")
            result.innerText = "The rival bid €" + str(rival_pay) + ". Sold to you!"
            result.className = "result good"
        else:
            result.innerText = "The rival bid €" + str(rival_pay) + ". You were outbid."
            result.className = "result bad"
        update_status()


# --- Print studio ---
@when("click", ".style-btn")
def choose_style(event):
    global print_style
    print_style = event.currentTarget.dataset.style
    for button in document.querySelectorAll(".style-btn"):
        button.classList.remove("selected")
    event.currentTarget.classList.add("selected")


@when("click", "#commission-btn")
def commission(event):
    global balance
    if balance < COMMISSION_PRICE:
        toast("Not enough money! You need €75.")
        return
    balance = balance - COMMISSION_PRICE
    title = "Text-Art (" + print_style + ")"
    collection.append(title)
    add_to_collection(title, "print", make_print(print_style))
    update_status()
    toast("Commission complete! Your print is on the wall.")
    check_game_over()


# --- Leaving and starting again ---
def end_game():
    count = len(collection)
    if count == 1:
        works = "1 work"
    else:
        works = str(count) + " works"
    get("#final-text").innerText = (
        name + ", you leave with " + works
        + " in your collection and €" + str(balance) + " in your pocket."
    )
    hide("#auction")
    show("#game-over")


@when("click", "#leave-btn")
def leave(event):
    end_game()


@when("click", "#restart-btn")
def restart(event):
    document.location.reload()


# --- Start: fill the wall with titles and prices, then open the doors ---
for number in range(len(ARTWORKS)):
    figure = get(".artwork[data-art='" + str(number) + "']")
    figure.querySelector(".title").innerText = ARTWORKS[number]["title"]
    figure.querySelector(".price").innerText = "from €" + str(ARTWORKS[number]["price"])

update_status()
hide("#loading")
show("#entrance")
