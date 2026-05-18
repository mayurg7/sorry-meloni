import streamlit as st

st.set_page_config(page_title="Sorry Meloni", page_icon="💖", layout="centered")

# ---------- Custom CSS for cute animations ----------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffd6e7 0%, #e0c3fc 50%, #fbc2eb 100%);
        background-attachment: fixed;
    }

    /* Floating hearts */
    .heart {
        position: fixed;
        top: -10vh;
        font-size: 2rem;
        animation: fall linear infinite;
        z-index: 0;
        opacity: 0.85;
        pointer-events: none;
    }
    @keyframes fall {
        0%   { transform: translateY(0) rotate(0deg); opacity: 1; }
        100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
    }

    /* Title */
    .title {
        text-align: center;
        font-size: 3.2rem;
        font-weight: 800;
        color: #d6336c;
        text-shadow: 2px 2px 8px #fff0f6;
        animation: pulse 2s ease-in-out infinite;
        margin-bottom: 0.2rem;
    }
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50%      { transform: scale(1.06); }
    }

    .subtitle {
        text-align: center;
        font-size: 1.3rem;
        color: #a4133c;
        margin-top: 0;
        margin-bottom: 2rem;
        font-style: italic;
    }

    /* Poem & message card */
    .card {
        background: rgba(255, 255, 255, 0.75);
        border-radius: 24px;
        padding: 2rem 2rem;
        box-shadow: 0 8px 32px rgba(214, 51, 108, 0.2);
        backdrop-filter: blur(10px);
        margin: 1rem 0;
        text-align: center;
        animation: floaty 4s ease-in-out infinite;
        position: relative;
        z-index: 1;
    }
    @keyframes floaty {
        0%, 100% { transform: translateY(0); }
        50%      { transform: translateY(-8px); }
    }

    .poem {
        font-family: 'Georgia', serif;
        font-size: 1.25rem;
        color: #6a040f;
        line-height: 2.1;
        white-space: pre-line;
    }

    .sorry-msg {
        font-size: 1.15rem;
        color: #590d22;
        line-height: 1.8;
    }

    /* Cute button */
    div.stButton > button {
        background: linear-gradient(45deg, #ff6b9d, #c44569);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.8rem 2.5rem;
        font-size: 1.2rem;
        font-weight: 700;
        box-shadow: 0 4px 15px rgba(255, 107, 157, 0.5);
        transition: transform 0.2s, box-shadow 0.2s;
        display: block;
        margin: 0 auto;
    }
    div.stButton > button:hover {
        transform: scale(1.08);
        box-shadow: 0 6px 25px rgba(255, 107, 157, 0.7);
        color: white;
    }
    </style>

    <div class="heart" style="left: 5%;  animation-duration: 7s;  animation-delay: 0s;">💖</div>
    <div class="heart" style="left: 15%; animation-duration: 9s;  animation-delay: 1s;">💕</div>
    <div class="heart" style="left: 25%; animation-duration: 6s;  animation-delay: 2s;">🌸</div>
    <div class="heart" style="left: 35%; animation-duration: 8s;  animation-delay: 0.5s;">💗</div>
    <div class="heart" style="left: 45%; animation-duration: 10s; animation-delay: 1.5s;">🌷</div>
    <div class="heart" style="left: 55%; animation-duration: 7.5s; animation-delay: 2.5s;">💖</div>
    <div class="heart" style="left: 65%; animation-duration: 9.5s; animation-delay: 0.2s;">🌹</div>
    <div class="heart" style="left: 75%; animation-duration: 6.5s; animation-delay: 1.8s;">💕</div>
    <div class="heart" style="left: 85%; animation-duration: 8.5s; animation-delay: 2.2s;">🌸</div>
    <div class="heart" style="left: 95%; animation-duration: 7s;  animation-delay: 0.8s;">💗</div>
    """,
    unsafe_allow_html=True,
)

# ---------- Header ----------
st.markdown('<div class="title">I\'m Sorry, Meloni 💖</div>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">A little something just for you...</p>', unsafe_allow_html=True)

# ---------- Poem ----------
st.markdown(
    """
    <div class="card">
      <div class="poem">
🌸 <b>For My Sweet Meloni</b> 🌸

Meloni, my heart aches when you're sad,
I'm sorry for the words that made you feel bad.
You're my sunshine, my sweetest delight,
Your smile alone makes everything right. 💕
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Sorry Message ----------
st.markdown(
    """
    <div class="card">
      <div class="sorry-msg">
        💌 <b>I'm truly, deeply sorry.</b><br><br>
        I'm sorry for anything I said that hurt you, for scolding you,
        and for making you feel anything less than the amazing person you are.
        You mean the whole world to me, Meloni. 🌍✨<br><br>
        Please don't be sad — your happiness is everything to me. 🥺💗
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Cute Button ----------
st.write("")
if st.button("Send Me a Smile 😊"):
    st.balloons()
    st.snow()
    st.markdown(
        """
        <div class="card" style="background: rgba(255, 230, 240, 0.9);">
          <div class="sorry-msg">
            🥰 You're the best, Meloni!<br>
            Thank you for being you. I love you to the moon and back. 🌙💖
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
