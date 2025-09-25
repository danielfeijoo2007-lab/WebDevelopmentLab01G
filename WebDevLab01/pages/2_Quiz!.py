import streamlit as st
import pandas as pd

st.set_page_config(page_title="Crystal Palace Quiz", layout="centered")



st.header("Which Crystal Palace Player Are You?")
st.write("Answer a few quick questions to find your Palace persona.")

st.write("---")

q1 = st.radio(  # NEW
    "1) What kind of Palace moment gets you out of your seat?",
    ["Fascinating dribbles and goals", "Whipped crosses & assists", "Clutch tackles and blocks"],
    index=None,
)

q2 = st.multiselect(  # NEW
    "2) Pick the skills you love to see (choose all that apply):",
    ["Dribbles", "Long-range curlers", "Crosses & cutbacks", "Free-kicks & corners",
     "Headers & marking", "Last-ditch tackles"],
)

q3 = st.selectbox(  # NEW
    "3) Pick a kit to wear to Selhurst:",
    ["Red & Blue stripes", "White away kit", "Black third kit"],
)

q4 = st.slider(  # NEW
    "4) How loud do you sing 'Glad All Over'?", 0, 10, 7
)

q5 = st.number_input(  # NEW
    "5) How many Palace matches have you watched this season?",
    min_value=0, max_value=60, value=5, step=1
)

if st.button("See my result"):
    scores = {
        "Eberechi Eze • Attacking Flair": 0,
        "Michael Olise • Wing Wizard": 0,
        "Marc Guéhi • Defensive Rock": 0,
    }

    if q1 == "Silky dribbles and nutmegs":
        scores["Eberechi Eze • Attacking Flair"] += 2
    elif q1 == "Whipped crosses & assists":
        scores["Michael Olise • Wing Wizard"] += 2
    elif q1 == "Clutch tackles and blocks":
        scores["Marc Guéhi • Defensive Rock"] += 2

    for c in q2:
        if c in {"Dribbles", "Long-range curlers"}:
            scores["Eberechi Eze • Attacking Flair"] += 1
        if c in {"Crosses & cutbacks", "Free-kicks & corners"}:
            scores["Michael Olise • Wing Wizard"] += 1
        if c in {"Headers & marking", "Last-ditch tackles"}:
            scores["Marc Guéhi • Defensive Rock"] += 1

    if q3 == "Red & Blue stripes":
        scores["Eberechi Eze • Attacking Flair"] += 1
    elif q3 == "White away kit":
        scores["Michael Olise • Wing Wizard"] += 1
    else:
        scores["Marc Guéhi • Defensive Rock"] += 1

    if q4 >= 7:
        for k in scores:
            scores[k] += 1
    if q5 >= 15:
        for k in scores:
            scores[k] += 1

    result = max(scores, key=scores.get)

    st.write("---")
    st.subheader("Your Palace Persona:")
    st.success(f"🦅 {result}")
    st.write("Up the Eagles!")
    st.image(
    [
        "WebDevLab01/Images/Palace1.jpg",
        "WebDevLab01/Images/Palace2.webp",
        "WebDevLab01/Images/Palace3.jpg",
    ],
    width=220,
)

