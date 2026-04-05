# ui/leaderboard.py

import streamlit as st

st.title("🏆 Agent Leaderboard")

data = [
    {"agent": "Rule Agent", "score": 65},
    {"agent": "LLM Agent", "score": 90},
    {"agent": "RL Agent", "score": 75}
]

st.table(data)