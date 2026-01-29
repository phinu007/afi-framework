import streamlit as st
import datetime

# ------------------ GLOBAL UI STYLE ------------------
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif;
}

/* ---- Typography Improvements (Readability Upgrade) ---- */

h1 {
    font-size: 2.1rem;
    line-height: 1.3;
}

h2 {
    font-size: 1.6rem;
    line-height: 1.35;
}

h3 {
    font-size: 1.35rem;
    line-height: 1.4;
}

p, li {
    font-size: 1.05rem;
    line-height: 1.6;
}

small, .stCaption {
    font-size: 0.9rem;
    color: #6b6b6b;
}

/* ---- Button Styling ---- */
.stButton>button {
    background-color: #111111;
    color: white;
    border-radius: 6px;
    padding: 0.6em 1.4em;
    border: none;
    font-size: 16px;
}
.stButton>button:hover {
    background-color: #222222;
}

/* ---- Expanders & Metrics ---- */
.stExpander {
    border: 1px solid #e5e5e5;
    border-radius: 6px;
}

[data-testid="stMetricValue"] {
    font-size: 32px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ------------------ PAGE SETUP ------------------
st.set_page_config(
    page_title="Attention Fragmentation Index (AFI)",
    layout="centered"
)

# ------------------ IDENTITY ANCHOR ------------------
st.header("Attention Fragmentation Index (AFI)")
st.caption(
    "A single-score metric to quantify digital attention disruption — analogous to BMI for cognitive attention."
)

st.write(
    "This framework demonstrates how everyday digital behavior signals "
    "can be formalized into an interpretable cognitive attention score."
)

st.caption("This is not a diagnosis. It is a behavioral pattern analysis.")
st.divider()

# ------------------ METRIC DEFINITION ------------------
with st.expander("How AFI is defined"):
    st.write("""
    The **Attention Fragmentation Index (AFI)** is computed as a weighted combination of:

    • **Interruption intensity** (notification frequency)  
    • **Exposure duration** (screen time)  
    • **Session instability** (engagement patterns)

    These signals are normalized to a **0–100 scale** to allow
    simple interpretation, comparison, and trend analysis.

    The objective is **interpretability**, not clinical precision.
    """)

st.divider()

# ------------------ SESSION STATE ------------------
if "afi_history" not in st.session_state:
    st.session_state.afi_history = []

# ------------------ INPUTS ------------------
st.subheader("Behavioral Inputs")

screen_time = st.slider("Daily screen time (hours)", 0, 16, 5)
sleep_hours = st.slider("Average sleep per night (hours)", 0, 10, 7)
notifications = st.slider("Notifications per day", 0, 200, 50)
tiredness = st.slider(
    "Self-reported mental fatigue (1 = low, 5 = high)", 1, 5, 3
)

main_app = st.selectbox(
    "Most used app category",
    ["Social Media", "Messaging", "Video Streaming", "Productivity", "Other"]
)

st.divider()

# ------------------ COMPUTE AFI ------------------
if st.button("Compute AFI Score"):

    with st.spinner("Computing attention fragmentation..."):
        pass

    # --------- SCORING LOGIC ----------
    score = 0
    if screen_time > 6:
        score += 2
    if sleep_hours < 6:
        score += 3
    if notifications > 80:
        score += 2
    if main_app == "Social Media":
        score += 2
    score += tiredness * 1.5

    # --------- INTERPRETATION ----------
    st.subheader("AFI Interpretation")

    if score <= 4:
        result_text = "Cognitive load appears stable."
    elif score <= 8:
        result_text = "Early signs of cognitive overload are present."
    else:
        result_text = "Patterns indicate high mental fatigue and fragmentation."

    st.write(result_text)

    # --------- EXPLAINABILITY ----------
    with st.expander("Why this AFI level?"):
        reasons = []

        if screen_time > 6:
            reasons.append("Extended daily screen exposure")
        if sleep_hours < 6:
            reasons.append("Reduced sleep duration")
        if notifications > 80:
            reasons.append("High interruption frequency")
        if main_app == "Social Media":
            reasons.append("High engagement with attention-fragmenting platforms")
        if tiredness >= 4:
            reasons.append("Elevated self-reported mental fatigue")

        if reasons:
            st.write("Primary contributing signals:")
            for r in reasons:
                st.write(f"- {r}")
        else:
            st.write("No dominant negative behavioral signals detected.")

    st.markdown("###")

    # --------- AFI SCORE ----------
    fragmentation = min(100, int((notifications * 0.5) + (screen_time * 5)))

    st.subheader("Cognitive Attention State")
    st.metric("Attention Fragmentation Index", f"{fragmentation} / 100")

    # --------- HISTORY ----------
    current_time = datetime.datetime.now().strftime("%H:%M")
    st.session_state.afi_history.append((current_time, fragmentation))

    # --------- TREND ANALYSIS ----------
    if len(st.session_state.afi_history) >= 2:
        values = [v for t, v in st.session_state.afi_history]

        st.subheader("AFI Trend Over Time")
        st.line_chart({"AFI": values})

        if values[-1] - values[-2] >= 15 and values[-1] >= 70:
            st.warning(
                "Sustained rise in attention fragmentation detected. "
                "Cognitive load appears to be increasing."
            )

    st.markdown("###")

    # --------- TRADE-OFF ANALYSIS ----------
    st.subheader("Minimum Trade-offs to Reduce AFI")

    tradeoffs = []

    if notifications > 60:
        tradeoffs.append("Reduce notification volume by approximately 30–40%")
    if sleep_hours < 7:
        tradeoffs.append("Increase sleep duration by approximately 1–1.5 hours")
    if screen_time > 7:
        tradeoffs.append("Reduce late-night screen exposure")

    if tradeoffs:
        st.write(
            "Reducing attention fragmentation typically requires trade-offs "
            "between availability, responsiveness, and rest:"
        )
        for t in tradeoffs[:2]:
            st.write(f"- {t}")
    else:
        st.write("No immediate behavioral trade-offs are required.")

    st.markdown("###")

    # --------- COUNTERFACTUAL ----------
    st.subheader("If these patterns remain unchanged")

    if score >= 6:
        st.write(
            "If current patterns persist, fragmented attention is likely "
            "to become the default cognitive baseline."
        )
    else:
        st.write(
            "If current patterns remain stable, cognitive balance is likely "
            "to be maintained."
        )

    st.markdown("###")

    # --------- ETHICAL FRAMING ----------
    st.subheader("What this framework does not imply")

    st.write("- This is not a motivation assessment.")
    st.write("- This is not a discipline evaluation.")
    st.write("- This is not an individual flaw.")

    st.caption(
        "The index reflects the interaction between human cognitive limits "
        "and modern digital environments."
    )

    st.divider()

    # --------- FINAL POSITIONING ----------
    st.caption(
        "This project does not aim to optimize prediction accuracy. "
        "Its contribution lies in formalizing attention fragmentation "
        "into a measurable, interpretable index."
    )

    st.markdown("<br><br>", unsafe_allow_html=True)
