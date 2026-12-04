
import streamlit as st
import streamlit.components.v1 as components
import random

st.set_page_config(
    page_title="Golf Master Game",
    page_icon="⛳",
    layout="wide"
)

# Initialize game state
if "score" not in st.session_state:
    st.session_state.score = 0

if "shots" not in st.session_state:
    st.session_state.shots = 0

if "distance" not in st.session_state:
    st.session_state.distance = 400

if "hole" not in st.session_state:
    st.session_state.hole = 1

if "message" not in st.session_state:
    st.session_state.message = "Ready for your first swing!"

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #102e23, #071c17);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.game-card {
    background: #174c37;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #39845c;
}

.metric {
    font-size: 30px;
    font-weight: bold;
    color: #b7f7b0;
}

.stButton button {
    background: #b7e85c;
    color: #102e23;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
    border: none;
    padding: 12px;
}

.stButton button:hover {
    background: #d3ff78;
    color: black;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<h1 style='text-align:center; color:#b7e85c !important;'>
    ⛳ GOLF MASTER
</h1>
<p style='text-align:center; font-size:18px;'>
    Welcome to the Ultimate Golf Challenge
</p>
""", unsafe_allow_html=True)

# Scoreboard
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="game-card">
        <h4>HOLE</h4>
        <div class="metric">{st.session_state.hole}/9</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="game-card">
        <h4>TOTAL SHOTS</h4>
        <div class="metric">{st.session_state.shots}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="game-card">
        <h4>SCORE</h4>
        <div class="metric">{st.session_state.score}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="game-card">
        <h4>DISTANCE</h4>
        <div class="metric">{st.session_state.distance} yd</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# Golf course HTML
components.html("""
<div style="
    background:linear-gradient(90deg,#246b38,#4e9c48,#246b38);
    border:5px solid #7bbd58;
    border-radius:20px;
    padding:20px;
    position:relative;
    height:340px;
    overflow:hidden;
    font-family:Arial;
">

    <div style="
        position:absolute;
        width:80%;
        height:100px;
        background:#c4b17a;
        top:110px;
        left:10%;
        border-radius:50%;
        opacity:0.8;
    "></div>

    <div style="
        position:absolute;
        left:75%;
        top:90px;
        width:65px;
        height:65px;
        background:#d5e7b0;
        border-radius:50%;
        border:5px solid white;
        text-align:center;
        line-height:65px;
        font-size:30px;
    ">⛳</div>

    <div style="
        position:absolute;
        left:12%;
        top:155px;
        font-size:35px;
    ">🏌️</div>

    <div style="
        position:absolute;
        left:20%;
        top:175px;
        font-size:20px;
    ">⚪</div>

    <div style="
        position:absolute;
        top:20px;
        left:20px;
        color:white;
        font-size:20px;
        font-weight:bold;
    ">🏞️ GOLF COURSE</div>

    <div style="
        position:absolute;
        bottom:15px;
        right:20px;
        color:white;
        font-size:14px;
    ">GREEN • FAIRWAY • SAND</div>

</div>
""", height=380)

st.write("")

# Game controls
st.subheader("🏌️ Your Swing")

left, right = st.columns(2)

with left:
    club = st.selectbox(
        "Choose your golf club",
        ["Driver", "Wood", "Iron", "Wedge", "Putter"]
    )

    power = st.slider(
        "Swing Power",
        min_value=10,
        max_value=100,
        value=70
    )

with right:
    accuracy = st.slider(
        "Shot Accuracy",
        min_value=10,
        max_value=100,
        value=80
    )

    wind = st.selectbox(
        "Wind Condition",
        ["Calm", "Light Wind", "Strong Wind"]
    )

# Swing button
if st.button("🏌️ TAKE YOUR SHOT"):

    st.session_state.shots += 1

    wind_effect = {
        "Calm": 1.0,
        "Light Wind": 0.9,
        "Strong Wind": 0.75
    }

    club_distance = {
        "Driver": 250,
        "Wood": 210,
        "Iron": 150,
        "Wedge": 80,
        "Putter": 20
    }

    distance_hit = (
        club_distance[club]
        * (power / 100)
        * wind_effect[wind]
        * random.uniform(0.85, 1.15)
    )

    accuracy_factor = accuracy / 100

    actual_distance = int(
        distance_hit * accuracy_factor
    )

    st.session_state.distance = max(
        0,
        st.session_state.distance - actual_distance
    )

    if st.session_state.distance <= 5:
        st.session_state.score += 1
        st.session_state.message = "🎉 Excellent! You completed the hole!"
        st.session_state.hole += 1

        if st.session_state.hole > 9:
            st.session_state.message = "🏆 Congratulations! You completed all 9 holes!"
            st.session_state.hole = 9
            st.balloons()
        else:
            st.session_state.distance = random.randint(300, 450)

    else:
        st.session_state.message = (
            f"🏌️ Great shot! You hit {actual_distance} yards. "
            f"{st.session_state.distance} yards remaining."
        )

    st.rerun()

# Results
st.markdown("---")

st.subheader("📢 Game Updates")

st.success(st.session_state.message)

# Reset game
if st.button("🔄 RESTART GAME"):
    st.session_state.score = 0
    st.session_state.shots = 0
    st.session_state.distance = 400
    st.session_state.hole = 1
    st.session_state.message = "Ready for your first swing!"
    st.rerun()

# Footer
st.markdown("""
<hr>
<p style='text-align:center; color:#b7e85c !important;'>
    ⛳ GOLF MASTER | Play • Practice • Win
</p>
""", unsafe_allow_html=True)
