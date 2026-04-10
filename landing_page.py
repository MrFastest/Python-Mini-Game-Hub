import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Mini Games Hub",
    page_icon="🎮",
    layout="wide"
)

# ---------------- HERO SECTION ----------------
st.markdown("""
# 🎮 Mini Games Hub
### Play classic games in one modern desktop app

A beautifully designed Python application featuring AI-powered games and smooth UI.

---
""")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
### 🚀 Why You’ll Love It

- 🎯 Multiple games in one app  
- 🧠 AI-powered gameplay (Minimax & Binary Search)  
- 🎨 Modern UI with animations  
- ⚡ Smooth and responsive experience  
- 📦 Single executable (no installation needed)  
    """)

with col2:
    st.markdown("### 📥 Download Now")

    st.link_button(
        "⬇ Download Latest Version",
        "https://github.com/Mrfastest/Python-Mini-Game-Hub/releases/latest"
    )

    st.caption("Windows (.exe file)")

# ---------------- GAMES SECTION ----------------
st.markdown("---")
st.header("🕹️ Games Included")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🎯 Rock Paper Scissors")
    st.write("Round-based gameplay with score tracking and smooth transitions.")

with col2:
    st.subheader("🔢 Number Guess Battle")
    st.write("Compete against AI using binary search logic.")

with col3:
    st.subheader("❌⭕ Tic Tac Toe")
    st.write("Challenge AI with Minimax algorithm (Hard mode).")

# ---------------- FEATURES ----------------
st.markdown("---")
st.header("✨ Features")

st.markdown("""
- 🎨 Clean and modern UI design  
- ⚡ Fast and lightweight  
- 🧠 Intelligent AI opponents  
- 🔁 Easy navigation between games  
- 📦 Portable executable (no setup required)  
""")

# ---------------- HOW TO USE ----------------
st.markdown("---")
st.header("🖥️ How to Play")

st.markdown("""
1. Click the download button above  
2. Open the `.exe` file  
3. Start playing instantly 🎉  
""")

# ---------------- WARNING ----------------
st.markdown("---")
st.warning("""
Windows may show a security warning because the app is not digitally signed.
Click **"More Info" → "Run Anyway"** to proceed.
""")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("### 👨‍💻 Built by Mrfastest")

st.markdown("⭐ If you like this project, consider giving it a star on GitHub!")