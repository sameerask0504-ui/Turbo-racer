
import streamlit as st
import random
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="Turbo Racer", page_icon="🏎️")

st.title("🏁 TURBO RACER")
st.caption("Dodge traffic and beat your high score!")

if "lane" not in st.session_state:
    st.session_state.lane = 1
    st.session_state.cars = []
    st.session_state.score = 0
    st.session_state.over = False
    st.session_state.last_tick = -1

tick = st_autorefresh(interval=500, key="race_clock")

if st.button("🔄 Restart", use_container_width=True):
    st.session_state.lane = 1
    st.session_state.cars = []
    st.session_state.score = 0
    st.session_state.over = False
    st.session_state.last_tick = -1
    st.rerun()

left, middle, right = st.columns(3)

with left:
    if st.button("⬅️ LEFT", use_container_width=True):
        if not st.session_state.over:
            st.session_state.lane = max(0, st.session_state.lane - 1)

with right:
    if st.button("RIGHT ➡️", use_container_width=True):
        if not st.session_state.over:
            st.session_state.lane = min(2, st.session_state.lane + 1)

if tick != st.session_state.last_tick:
    st.session_state.last_tick = tick

    if not st.session_state.over:
        st.session_state.cars = [
            (row + 1, lane)
            for row, lane in st.session_state.cars
            if row < 6
        ]

        if tick % 2 == 0:
            new_lane = random.randint(0, 2)
            st.session_state.cars.append((0, new_lane))

        if (6, st.session_state.lane) in st.session_state.cars:
            st.session_state.over = True
        else:
            st.session_state.score += 1

st.metric("⭐ Score", st.session_state.score)

st.markdown("### 🛣️ Race track")

for row in range(7):
    cols = st.columns(3)
    for lane in range(3):
        if row == 6 and lane == st.session_state.lane:
            symbol = "🏎️"
        elif (row, lane) in st.session_state.cars:
            symbol = "🚙"
        else:
            symbol = "⬛"

        cols[lane].markdown(
            f"<div style='background:#555;padding:13px;"
            f"text-align:center;font-size:27px;border:1px dashed white'>"
            f"{symbol}</div>",
            unsafe_allow_html=True
        )

if st.session_state.over:
    st.error("💥 GAME OVER! Tap Restart to race again.")
else:
    st.success("🏁 Keep driving! Avoid the traffic.")
