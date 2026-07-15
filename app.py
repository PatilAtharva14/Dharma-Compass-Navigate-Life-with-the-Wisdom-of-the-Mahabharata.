import streamlit as st

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Mahabharata Decision Helper", layout="centered")

# -------------------------------
# ANCIENT THEME CSS 🎨
# -------------------------------
st.markdown("""
<style>
body {
    background-color: #0e0b0a;
}
.main {
    background: linear-gradient(180deg, #1a120b, #3b2f2f);
    color: #f5deb3;
}
h1, h2, h3 {
    color: #d4af37;
    text-align: center;
}
.stTextInput>div>div>input {
    background-color: #2c1b0c;
    color: #f5deb3;
}
.stButton>button {
    background-color: #d4af37;
    color: black;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# TITLE
# -------------------------------
st.title("⚔️ Dharma Decision Helper")
st.write("Ancient Wisdom from the Mahabharata")

# -------------------------------
# DATASET
# -------------------------------
data = [
    {
        "keywords": ["confused", "doubt", "uncertain", "decision", "dilemma"],
        "character": "Arjuna",
        "lesson": "Arjuna faced confusion before the war and sought guidance.",
        "advice": "Take time to reflect and seek clarity before acting."
    },
    {
        "keywords": ["right", "wrong", "truth", "ethics", "moral"],
        "character": "Yudhishthira",
        "lesson": "Yudhishthira always choose dharma and truth.",
        "advice": "Choose ethics over temporary gains."
    },
    {
        "keywords": ["strategy", "plan", "smart", "money", "profit"],
        "character": "Krishna",
        "lesson": "Krishna guided others with wisdom and strategy.",
        "advice": "Balance intelligence with righteousness."
    },
    {
        "keywords": ["loyalty", "friend", "support", "relationship"],
        "character": "Karna",
        "lesson": "Karna stayed loyal even when it conflicted with dharma.",
        "advice": "Be loyal, but do not support wrong actions."
    }
]


# -------------------------------
# INPUT
# -------------------------------
user_input = st.text_input("🧠 Describe your situation:")

# -------------------------------
# PROCESS
# -------------------------------
if st.button("🔍 Seek Guidance"):
    found = False

    for item in data:
        for word in item["keywords"]:
            if word in user_input.lower():
                st.success("🕉️ Guidance Found")

                st.markdown(f"### 🧙 Character: {item['character']}")
                st.markdown(f"### 📜 Lesson:\n{item['lesson']}")
                st.markdown(f"### 💡 Advice:\n{item['advice']}")

                found = True
                break
        if found:
            break

    if not found:
        st.warning("Try describing your situation differently (e.g., confusion, loyalty, right/wrong).")

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")
st.markdown("⚔️ Guided by Dharma • Inspired by Mahabharata")
