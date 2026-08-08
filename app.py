import streamlit as st
import base64

# Page configuration
st.set_page_config(
    page_title="Happy Independence Day 🇮🇳",
    page_icon="🇮🇳",
    layout="centered"
)

# -------------------------------
# JPG Background
# -------------------------------

def set_background(image_file):
    with open(image_file, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    background = f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """

    st.markdown(background, unsafe_allow_html=True)

set_background("tricolor_yarn_basket_wallpaper.jpg")

# -----------------------------
# AUTOPLAY BACKGROUND MUSIC
# -----------------------------

def autoplay_music(file_path):
    with open(file_path, "rb") as audio_file:
        audio_bytes = audio_file.read()

    audio_base64 = base64.b64encode(audio_bytes).decode()

    audio_html = f"""
    <audio autoplay loop>
        <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
    </audio>

    <script>
        const audio = document.querySelector("audio");
        audio.volume = 0.5;
        audio.play().catch(function(error) {{
            console.log("Autoplay blocked by browser:", error);
        }});
    </script>
    """

    st.markdown(audio_html, unsafe_allow_html=True)
#-------------------------------
#flowers animation
#-------------------------------

def flower_animation():
    st.markdown("""
    <style>
    .flower {
        position: fixed;
        top: -50px;
        font-size: 25px;
        z-index: 9999;
        pointer-events: none;
        animation: fall linear infinite;
    }

    @keyframes fall {
        0% {
            transform: translateY(-50px) rotate(0deg);
            opacity: 10;
        }

        100% {
            transform: translateY(110vh) rotate(360deg);
            opacity: 10;
        }
    }

    .flower:nth-child(1) {
        left: 5%;
        animation-duration: 7s;
        animation-delay: 0s;
    }

    .flower:nth-child(2) {
        left: 15%;
        animation-duration: 9s;
        animation-delay: 2s;
    }

    .flower:nth-child(3) {
        left: 25%;
        animation-duration: 6s;
        animation-delay: 1s;
    }

    .flower:nth-child(4) {
        left: 35%;
        animation-duration: 8s;
        animation-delay: 3s;
    }

    .flower:nth-child(5) {
        left: 45%;
        animation-duration: 10s;
        animation-delay: 1s;
    }

    .flower:nth-child(6) {
        left: 55%;
        animation-duration: 7s;
        animation-delay: 4s;
    }

    .flower:nth-child(7) {
        left: 65%;
        animation-duration: 9s;
        animation-delay: 2s;
    }

    .flower:nth-child(8) {
        left: 75%;
        animation-duration: 6s;
        animation-delay: 0s;
    }

    .flower:nth-child(9) {
        left: 85%;
        animation-duration: 8s;
        animation-delay: 3s;
    }

    .flower:nth-child(10) {
        left: 95%;
        animation-duration: 10s;
        animation-delay: 1s;
    }
    </style>

    <div class="flower">🌸</div>
    <div class="flower">🌼</div>
    <div class="flower">🌺</div>
    <div class="flower">🌸</div>
    <div class="flower">🌼</div>
    <div class="flower">🌺</div>
    <div class="flower">🌸</div>
    <div class="flower">🌼</div>
    <div class="flower">🌺</div>
    <div class="flower">🌸</div>
    """, unsafe_allow_html=True)




name = st.text_input("Your name here :")
if st.button("submit"):
  st.title("  🥳HAPPY INDEPENDENCE DAY🎉")
  autoplay_music("patriotic_song.mp3")
  st.balloons()
  flower_animation()
  st.header(f"Hello {name.title()}!") 
  st.header("S.P Yarns wishes you and your family a Happy 15th August 🎊🥳🎉")
  st.header("On this Independence Day, let us celebrate the spirit of freedom, unity, and progress.")
  st.header("Just as every thread in a yarn comes together to create strength and beauty,") 
  st.header("may we continue working together to weave a brighter future for our nation.")
  st.header("Just as countless threads come together to create a strong yarn,") 
  st.header("the unity of millions of Indians makes our nation stronger every day.") 
  st.header("Let's continue weaving the fabric of progress, pride, and prosperity.")
  st.header("🎊💛💚💛💚Jai Hind!💚💛💚💛🎊🎉")

  # -----------------------------
  # Bottom 4 Images
  # -----------------------------

  st.markdown("---")


  col1, col2, col3, col4 = st.columns(4)

  with col1:
      st.image("1755244425703.jpg", use_container_width=True)

  with col2:
      st.image("1755244431238.jpg", use_container_width=True)

  with col3:
      st.image("1755244432977.jpg", use_container_width=True)

  with col4:
      st.image("1781809442125.jpg", use_container_width=True)

  st.markdown("---")
  st.write("We are proud exporters to :")
  st.image("ChatGPT Image Aug 9, 2026, 12_41_22 AM.png", use_container_width=True)

st.markdown("---")
st.write("made with 💕 using Python VS Code and Streamlit")
