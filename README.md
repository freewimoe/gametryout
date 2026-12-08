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

## Web version with PyScript (v03)

The folder `docs/` holds a second version that looks like a real gallery:

- `index.html` – the rooms of the gallery (structure)
- `style.css` – light, colours and golden frames (design)
- `main.py` – the rules of the game in Python (logic)

PyScript runs `main.py` directly in the visitor's browser (MicroPython compiled to
WebAssembly), so no Python server is needed. It is published with GitHub Pages
(Settings → Pages → Branch `main`, folder `/docs`).

Want real pictures instead of the CSS paintings? Put the image files into `docs/`
and change `.painting-0` etc. in `style.css` to
`background: url("my-picture.jpg") center / cover;`
