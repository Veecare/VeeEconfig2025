import streamlit as st
import random

# --- Electron configurations for atomic numbers 20–50 ---
elements_counts = {
    20: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2},
    21: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":1},
    22: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":2},
    23: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":3},
    24: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":1,"3d":5},  # Cr exception
    25: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":5},
    26: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":6},
    27: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":7},
    28: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":8},
    29: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":1,"3d":10},  # Cu exception
    30: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2},
    31: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":1},
    32: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":2},
    33: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":3},
    34: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":4},
    35: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":5},
    36: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6},
    37: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":1},
    38: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2},
    39: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":1},
    40: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":2},
    41: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":1,"4d":4},  # Nb
    42: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":1,"4d":5},  # Mo
    43: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":4},
    44: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":1,"4d":7},
    45: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":7},
    46: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":8},
    47: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":1,"4d":10}, # Ag
    48: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":10},
    49: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":10,"5p":1},
    50: {"1s":2,"2s":2,"2p":6,"3s":2,"3p":6,"4s":2,"3d":10,"4p":6,"5s":2,"4d":10,"5p":2}
}

# --- Session state ---
if "score" not in st.session_state: st.session_state.score = 0
if "current" not in st.session_state: st.session_state.current = random.randint(20,50)
if "visual_state" not in st.session_state: st.session_state.visual_state = {}
if "text_input" not in st.session_state: st.session_state.text_input = ""

st.title("Electron Configuration Game 20–50")
st.write(f"Atomic Number: {st.session_state.current}")

# --- Get relevant orbitals for this element ---
current_orbitals = list(elements_counts[st.session_state.current].keys())

# --- Visual orbital input ---
st.subheader("Visual Orbital Mode")
cols = st.columns(len(current_orbitals))
max_electrons = {"s":2,"p":6,"d":10}
for i, orb in enumerate(current_orbitals):
    val = st.number_input(
        orb, min_value=0, max_value=max_electrons[orb[-1]],
        value=st.session_state.visual_state.get(orb,0), key=f"vis_{orb}"
    )
    st.session_state.visual_state[orb] = val

# --- Text input mode ---
st.subheader("Text Input Mode")
text_input = st.text_input("Enter configuration (e.g. 1s2 2s2 2p6 ...):",
                           value=st.session_state.text_input)
st.session_state.text_input = text_input

# --- Check Answer ---
if st.button("Check Answer"):
    expected = elements_counts[st.session_state.current]
    visual_correct = all(st.session_state.visual_state.get(k,0) == v for k,v in expected.items())
    user_text = text_input.replace(" ","").lower()
    expected_text = "".join([f"{k}{v}" for k,v in expected.items()]).lower()
    text_correct = user_text == expected_text

    if visual_correct or text_correct:
        st.success("✅ Correct!")
        st.session_state.score += 1
        # Next element
        st.session_state.current = random.randint(20,50)
        st.session_state.visual_state = {}
        st.session_state.text_input = ""
    else:
        st.error(f"❌ Incorrect! Correct: {' '.join([f'{k}{v}' for k,v in expected.items()])}")

st.write(f"Score: {st.session_state.score}")

# --- Next Element button ---
if st.button("Next Element"):
    st.session_state.current = random.randint(20,50)
    st.session_state.visual_state = {}
    st.session_state.text_input = ""
