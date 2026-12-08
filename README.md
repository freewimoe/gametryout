# The Virtual Art Gallery Auction House

A small Python game, rebuilt as a web app with [Streamlit](https://streamlit.io).

Visitors start with €500, bid against a rival in the live auction room,
commission text-art prints and build their own collection.

## Run locally

```
pip install streamlit
streamlit run app.py
```

In Thonny you can also just press **Run**: the script starts Streamlit itself
and opens the game in your browser.

## How it differs from the console version

- `input()` is replaced by input fields and buttons.
- There is no `while` loop: every click reruns the script from top to bottom.
- Values that must survive a click (balance, collection) live in `st.session_state`.
