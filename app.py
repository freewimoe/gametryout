import random
import streamlit as st

# --- Start helper for Thonny (or any normal "Run" button) ---
# A Streamlit app must be started with "streamlit run app.py".
# If this file is started normally, it starts Streamlit itself.
from streamlit import runtime
if not runtime.exists():
    import sys
    import subprocess
    subprocess.run([sys.executable, "-m", "streamlit", "run", __file__])
    sys.exit()

# ---------------------------------------------------------
# The Virtual Art Gallery Auction House - Streamlit version
# ---------------------------------------------------------
# Big difference to the console version:
# There is no while loop and no input().
# Every click on a button runs this whole script again from top to bottom.
# Values we want to keep (balance, collection) live in st.session_state.

# The artworks from the website (instead of "Artwork Number 1-3")
ARTWORKS = [
    {"title": "Colors that tell stories", "start_price": 200.0},
    {"title": "Calm forms and clean lines", "start_price": 150.0},
    {"title": "Small details, new perspectives", "start_price": 120.0},
]

COMMISSION_PRICE = 75.0

# --- Lesson 1: Variables, but stored so they survive every rerun ---
if "balance" not in st.session_state:
    st.session_state.balance = 500.0
    st.session_state.collection = []      # titles of the artworks you own
    st.session_state.current_art = random.choice(ARTWORKS)
    st.session_state.message = ""
    st.session_state.left = False

st.title("🖼️ The Virtual Art Gallery Auction House")

# --- Name (replaces input("Enter your Art Collector name: ")) ---
name = st.text_input("Your Art Collector name")
if name == "":
    st.info("Please enter your name to enter the gallery.")
    st.stop()  # stops the script here until a name is typed

# --- Leaving the gallery / game over (replaces: while balance > 0) ---
if st.session_state.left or st.session_state.balance <= 0:
    st.header("Game Over. You left the gallery!")
    st.write("Your collection:", st.session_state.collection)
    if st.button("Start again"):
        st.session_state.clear()
        st.rerun()
    st.stop()

st.write("Welcome to the Grand Python Art Gallery,", name)

# --- Status (replaces the print() lines at the top of the loop) ---
col1, col2 = st.columns(2)
col1.metric("Your balance", f"€{st.session_state.balance:.2f}")
col2.metric("Artworks owned", len(st.session_state.collection))

# Show the result of the last action
if st.session_state.message != "":
    st.info(st.session_state.message)

# --- Menu (replaces "Where to? (1-3)") ---
room = st.radio(
    "Where to?",
    ["Live Auction Room", "Commission Text-Art", "My Collection"],
    horizontal=True,
)

# --- Lesson 2: Decision tree ---
if room == "Live Auction Room":
    art = st.session_state.current_art
    st.subheader(f"Now on auction: {art['title']}")
    st.write(f"Starting price: €{art['start_price']:.2f}")

    pay = st.number_input("Your bid (€)", min_value=0.0, step=10.0)

    if st.button("Place bid"):
        if pay < art["start_price"]:
            st.session_state.message = "Bid rejected! Too low."
        elif pay > st.session_state.balance:
            st.session_state.message = "Bid rejected! Not enough money."
        else:
            rival_pay = random.randint(1, 500)
            if pay > rival_pay:
                st.session_state.balance = st.session_state.balance - pay
                st.session_state.collection.append(art["title"])
                st.session_state.message = (
                    f"Rival bid €{rival_pay}. Success! You won '{art['title']}'!"
                )
            else:
                st.session_state.message = (
                    f"Rival bid €{rival_pay}. You were outbid!"
                )
            # next artwork comes up
            st.session_state.current_art = random.choice(ARTWORKS)
        st.rerun()

elif room == "Commission Text-Art":
    st.subheader(f"Commission a print (€{COMMISSION_PRICE:.2f})")
    style = st.selectbox("Choose style", ["classic", "modern", "other"])

    if st.button("Commission"):
        if st.session_state.balance >= COMMISSION_PRICE:
            st.session_state.balance = st.session_state.balance - COMMISSION_PRICE

            # Lesson 3: loop to build the text-art
            print_text = ""
            for x in range(4):
                if style == "classic":
                    print_text = print_text + " * * * * * * * * \n"
                elif style == "modern":
                    print_text = print_text + " / \\ / \\ / \\ / \\ \n"
            if style == "other":
                print_text = " [ Blank Canvas ] "

            st.session_state.collection.append(f"Text-Art ({style})")
            st.session_state.message = "Commission complete!"
            st.session_state.last_print = print_text
        else:
            st.session_state.message = "Not enough money! Need €75.00."
        st.rerun()

    # Show the last print (it survives the rerun in session_state)
    if "last_print" in st.session_state:
        st.write("--- Your Print ---")
        st.code(st.session_state.last_print)

elif room == "My Collection":
    st.subheader("My Collection")
    if len(st.session_state.collection) == 0:
        st.write("You don't own any artworks yet.")
    for title in st.session_state.collection:
        st.write("🖼️", title)

st.divider()
if st.button("Leave Gallery"):
    st.session_state.left = True
    st.rerun()
