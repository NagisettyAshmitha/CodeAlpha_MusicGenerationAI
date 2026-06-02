import streamlit as st
import random
from music21 import stream, note

st.set_page_config(
    page_title="AI Music Generator",
    page_icon="🎵"
)
st.markdown("""
<style>

.stApp{
background:linear-gradient(
135deg,
#000000,
#0f172a,
#111827
);
color:white;
}

h1,h2,h3,p{
color:white;
}

.stButton button{
background:linear-gradient(
90deg,
#06b6d4,
#2563eb
);
color:white;
border:none;
border-radius:10px;
height:50px;
font-size:18px;
font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

st.title("🎵 AI Music Generator")

st.write(
    "Generate simple music using AI-inspired note prediction."
)

with open("notes.txt") as f:
    data = f.read().split()

if st.button("Generate Music"):

    generated = []

    current = random.choice(data)

    for _ in range(20):

        generated.append(current)

        current = random.choice(data)

    st.success("Music Generated!")

    st.write("Generated Notes:")

    st.code(" ".join(generated))

    melody = stream.Stream()

    for n in generated:
        melody.append(note.Note(n))

    melody.write(
        'midi',
        fp='generated_music.mid'
    )

    st.info(
        "MIDI file saved as generated_music.mid"
    )