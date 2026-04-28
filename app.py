import streamlit as st
import threading
from audio_stream import start_stream, audio_queue
from asr_stream import asr_worker
from llm_stream import llm_worker
from tts_stream import tts_worker
from player import player_worker
import queue

text_queue = queue.Queue()
llm_queue = queue.Queue()
tts_audio_queue = queue.Queue()

st.title("🎙️ Real-Time Voice Agent")


st.sidebar.header("Agent Persona")
personality = st.sidebar.selectbox(
    "Choose Persona",
    ["Friendly Assistant", "Storyteller", "Tech Expert"]
)


if personality == "Storyteller":
    instr = "You are a creative storyteller. Answer everything with a short, engaging story or metaphor."
elif personality == "Tech Expert":
    instr = "You are a senior software engineer. Provide technical, concise, and professional advice."
else:
    instr = "You are a friendly and helpful assistant."


if st.button("🚀 Start Voice Agent"):

    start_stream()

    threading.Thread(target=asr_worker, args=(audio_queue, text_queue), daemon=True).start()
    threading.Thread(target=llm_worker, args=(text_queue, llm_queue, instr), daemon=True).start()
    threading.Thread(target=tts_worker, args=(llm_queue, tts_audio_queue), daemon=True).start()
    threading.Thread(target=player_worker, args=(tts_audio_queue,), daemon=True).start()

    st.success("Agent is running... speak now!")
