# ui/dashboard.py

import streamlit as st
import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"


def _particle_background_html():
    """Decorative floating particles; deterministic layout across Streamlit reruns."""
    parts = ['<div class="ci-particle-host"><div class="ci-particle-bg" aria-hidden="true">']
    n = 72
    for i in range(n):
        # vw/vh tie positions to the viewport (full window), not the Streamlit column box
        left_vw = 1 + (i * 19) % 97
        top_vh = 1 + (i * 27) % 96
        delay = round((i * 0.31) % 7.5, 2)
        dur = 8 + (i % 14)
        mod3 = i % 3
        if i % 5 == 0:
            cls = "ci-particle ci-particle--soft"
            if mod3 == 1:
                cls += " ci-particle--b"
            elif mod3 == 2:
                cls += " ci-particle--c"
            px_w, px_h = 6, 6
        else:
            cls = "ci-particle"
            if mod3 == 1:
                cls += " ci-particle--b"
            elif mod3 == 2:
                cls += " ci-particle--c"
            px_w = 2 if i % 3 else 3
            px_h = px_w
        hue = i % 3
        if hue == 0:
            bg = "rgba(34,211,238,0.92)"
            glow = "0 0 14px rgba(34,211,238,0.55),0 0 28px rgba(34,211,238,0.18)"
        elif hue == 1:
            bg = "rgba(165,180,252,0.88)"
            glow = "0 0 16px rgba(99,102,241,0.48),0 0 32px rgba(99,102,241,0.15)"
        else:
            bg = "rgba(248,250,252,0.48)"
            glow = "0 0 12px rgba(255,255,255,0.32)"
        parts.append(
            f'<span class="{cls}" style="left:{left_vw}vw;top:{top_vh}vh;width:{px_w}px;height:{px_h}px;'
            f'background:{bg};box-shadow:{glow};animation-delay:{delay}s;animation-duration:{dur}s;"></span>'
        )
    parts.append("</div></div>")
    return "".join(parts)


st.set_page_config(page_title="CI Optimizer AI", layout="wide")

# =========================

# 🔥 GOD LEVEL UI CSS

# =========================

st.markdown("""

<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=JetBrains+Mono:wght@400;500&display=swap');

/* 🌌 Dynamic background + depth */
[data-testid="stAppViewContainer"] {
    position: relative;
    isolation: isolate;
    overflow-x: clip;
    background-color: #050810;
    background-image:
        linear-gradient(165deg, rgba(12, 18, 34, 0.96) 0%, rgba(8, 12, 22, 0.98) 45%, #060912 100%);
    color: #e2e8f0;
    font-family: "DM Sans", system-ui, -apple-system, sans-serif;
    min-height: 100vh;
}

[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: -25%;
    z-index: 0;
    pointer-events: none;
    background:
        radial-gradient(ellipse 42% 48% at 18% 28%, rgba(6, 182, 212, 0.36), transparent 58%),
        radial-gradient(ellipse 38% 44% at 82% 72%, rgba(99, 102, 241, 0.32), transparent 55%),
        radial-gradient(ellipse 35% 40% at 55% 18%, rgba(139, 92, 246, 0.2), transparent 50%);
    animation: orbDriftA 20s ease-in-out infinite alternate;
    will-change: transform;
}

[data-testid="stAppViewContainer"]::after {
    content: "";
    position: fixed;
    inset: -20%;
    z-index: 0;
    pointer-events: none;
    opacity: 0.88;
    background:
        radial-gradient(ellipse 55% 50% at 72% 38%, rgba(14, 165, 233, 0.16), transparent 52%),
        radial-gradient(ellipse 50% 48% at 28% 82%, rgba(79, 70, 229, 0.2), transparent 54%),
        linear-gradient(
            118deg,
            rgba(6, 182, 212, 0.06) 0%,
            transparent 38%,
            rgba(99, 102, 241, 0.07) 62%,
            transparent 100%
        );
    background-size: 100% 100%, 100% 100%, 220% 220%;
    animation: orbDriftB 26s ease-in-out infinite alternate, meshFlow 14s ease-in-out infinite;
    will-change: transform, background-position;
}

@keyframes orbDriftA {
    0% { transform: translate(0%, 0%) rotate(0deg) scale(1); }
    100% { transform: translate(7%, -9%) rotate(10deg) scale(1.1); }
}

@keyframes orbDriftB {
    0% { transform: translate(0%, 0%) rotate(0deg) scale(1.06); opacity: 0.72; }
    100% { transform: translate(-9%, 7%) rotate(-8deg) scale(1); opacity: 0.92; }
}

@keyframes meshFlow {
    0%, 100% { background-position: 0% 40%, 0% 40%, 0% 50%; }
    50% { background-position: 0% 40%, 0% 40%, 100% 50%; }
}

/* z-index: particles sit at 1 above orbs (0); UI above particles */
[data-testid="stAppViewContainer"] .main,
[data-testid="stAppViewContainer"] [data-testid="stSidebar"],
[data-testid="stAppViewContainer"] [data-testid="stHeader"] {
    position: relative;
    z-index: 2;
}

/* Opacity-only: transform on .main breaks position:fixed → viewport for descendants */
[data-testid="stAppViewContainer"] .main {
    animation: fadeInUp 0.55s ease-out both;
}

@keyframes fadeInUp {
    from { opacity: 0; }
    to { opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
    [data-testid="stAppViewContainer"]::before,
    [data-testid="stAppViewContainer"]::after {
        animation: none;
        transform: none;
        opacity: 0.85;
    }
    [data-testid="stAppViewContainer"] .main { animation: none; }
    .ci-particle { animation: none !important; }
}

/* 🧊 GLASS MAIN CONTAINER */
.block-container {
    position: relative;
    z-index: 2;
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.07) 0%, rgba(255, 255, 255, 0.025) 100%);
    backdrop-filter: blur(32px) saturate(150%);
    -webkit-backdrop-filter: blur(32px) saturate(150%);
    border-radius: 22px;
    padding: 2.35rem 2.6rem 2.6rem;
    max-width: 1200px;
    margin: 0 auto;
    border: 1px solid rgba(148, 163, 184, 0.14);
    box-shadow:
        0 8px 40px rgba(0, 0, 0, 0.4),
        0 0 0 1px rgba(255, 255, 255, 0.05) inset,
        0 1px 0 rgba(255, 255, 255, 0.08) inset;
}

/* ✨ TITLE */
h1 {
    text-align: center;
    font-family: "DM Sans", system-ui, sans-serif;
    font-size: clamp(2rem, 5vw, 3rem);
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.2;
    margin: 0.5rem 0 1.75rem;
    text-shadow:
        0 0 40px rgba(6, 182, 212, 0.35),
        0 2px 20px rgba(99, 102, 241, 0.25);
}

/* 🧠 HEADINGS */
h2, h3 {
    color: #cbd5e1;
    font-family: "DM Sans", system-ui, sans-serif;
    font-weight: 600;
    letter-spacing: -0.015em;
    margin-top: 1.75rem;
    margin-bottom: 0.85rem;
    padding-bottom: 0.35rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.15);
}

/* Body text */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #94a3b8;
    line-height: 1.65;
}

[data-testid="stMarkdownContainer"] strong {
    color: #e2e8f0;
    font-weight: 600;
}

/* 🔘 BUTTON */
.stButton {
    display: flex;
    justify-content: center;
    margin: 0.5rem 0 1.25rem;
}

.stButton > button {
    background: linear-gradient(135deg, #0891b2 0%, #4f46e5 50%, #6366f1 100%);
    border-radius: 14px;
    padding: 0.85rem 1.75rem;
    font-weight: 600;
    font-family: "DM Sans", system-ui, sans-serif;
    font-size: 0.95rem;
    letter-spacing: 0.01em;
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: #f8fafc !important;
    box-shadow:
        0 2px 12px rgba(6, 182, 212, 0.25),
        0 4px 20px rgba(79, 70, 229, 0.2);
    transition: transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1),
                box-shadow 0.22s ease,
                filter 0.22s ease;
}

.stButton > button:hover {
    transform: translateY(-2px) scale(1.02);
    box-shadow:
        0 6px 28px rgba(6, 182, 212, 0.35),
        0 8px 32px rgba(99, 102, 241, 0.3);
    filter: brightness(1.06);
}

.stButton > button:active {
    transform: translateY(0) scale(0.99);
    transition-duration: 0.1s;
}

/* 📊 METRICS */
section[data-testid="stMetric"] {
    background: linear-gradient(160deg, rgba(255, 255, 255, 0.07) 0%, rgba(255, 255, 255, 0.03) 100%);
    padding: 1.35rem 1.25rem;
    border-radius: 16px;
    border: 1px solid rgba(148, 163, 184, 0.14);
    box-shadow:
        0 4px 16px rgba(0, 0, 0, 0.2),
        0 0 0 1px rgba(255, 255, 255, 0.03) inset;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

section[data-testid="stMetric"]:hover {
    border-color: rgba(6, 182, 212, 0.25);
    box-shadow:
        0 6px 24px rgba(0, 0, 0, 0.25),
        0 0 24px rgba(6, 182, 212, 0.08);
}

[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.02em;
}

[data-testid="stMetricValue"] {
    color: #f1f5f9 !important;
    font-family: "JetBrains Mono", ui-monospace, monospace;
    font-weight: 500 !important;
}

/* 📈 CHART */
canvas {
    border-radius: 14px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
}

[data-testid="stLineChart"] {
    padding: 0.75rem 0;
}

/* 📋 TABLE */
[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(148, 163, 184, 0.12);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.22);
}

[data-testid="stDataFrame"] > div {
    font-family: "JetBrains Mono", ui-monospace, monospace;
    font-size: 0.85rem;
}

/* Alerts */
div[data-baseweb="notification"] {
    border-radius: 12px !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.stAlert {
    border-radius: 12px !important;
    border: 1px solid rgba(148, 163, 184, 0.12) !important;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
}

/* Spinner */
[data-testid="stSpinner"] {
    color: #22d3ee !important;
}

/* Column gap for metrics row */
[data-testid="column"] {
    padding: 0.35rem;
}

/* 🔥 SCROLLBAR */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}
::-webkit-scrollbar-track {
    background: rgba(15, 23, 42, 0.5);
    border-radius: 10px;
}
::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #0891b2, #6366f1);
    border-radius: 10px;
    border: 2px solid transparent;
    background-clip: padding-box;
}
::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(180deg, #06b6d4, #818cf8);
    background-clip: padding-box;
}

/* ✦ Floating particles — full viewport layer (fixed to browser, not the narrow main column) */
.ci-particle-host {
    position: relative;
    width: 100%;
    height: 0;
    margin: 0 !important;
    padding: 0 !important;
    overflow: visible !important;
    pointer-events: none;
}

.ci-particle-bg {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    right: 0 !important;
    bottom: 0 !important;
    width: 100vw !important;
    max-width: 100vw !important;
    height: 100vh !important;
    height: 100dvh !important;
    min-height: -webkit-fill-available !important;
    margin: 0 !important;
    padding: 0 !important;
    z-index: 1 !important;
    pointer-events: none !important;
    overflow: visible !important;
    box-sizing: border-box !important;
}

.ci-particle {
    position: absolute;
    border-radius: 50%;
    will-change: transform, opacity;
    animation-name: particleFloatA;
    animation-timing-function: ease-in-out;
    animation-iteration-count: infinite;
    animation-direction: alternate;
}

.ci-particle--b {
    animation-name: particleFloatB;
}

.ci-particle--c {
    animation-name: particleFloatC;
}

.ci-particle--soft {
    filter: blur(2px);
    opacity: 0.5;
}

@keyframes particleFloatA {
    0% { transform: translate3d(0, 0, 0) scale(1) rotate(0deg); opacity: 0.3; }
    25% { transform: translate3d(36px, -42px, 0) scale(1.18) rotate(6deg); opacity: 0.95; }
    50% { transform: translate3d(-28px, 24px, 0) scale(1.05) rotate(-5deg); opacity: 0.65; }
    75% { transform: translate3d(22px, 48px, 0) scale(1.12) rotate(4deg); opacity: 0.88; }
    100% { transform: translate3d(-18px, -56px, 0) scale(1) rotate(0deg); opacity: 0.4; }
}

@keyframes particleFloatB {
    0% { transform: translate3d(0, 0, 0) scale(1) rotate(0deg); opacity: 0.35; }
    25% { transform: translate3d(-40px, 32px, 0) scale(1.14) rotate(-7deg); opacity: 0.9; }
    50% { transform: translate3d(32px, -36px, 0) scale(1.08) rotate(5deg); opacity: 0.7; }
    75% { transform: translate3d(-24px, -52px, 0) scale(1.2) rotate(-3deg); opacity: 0.85; }
    100% { transform: translate3d(20px, 40px, 0) scale(1) rotate(0deg); opacity: 0.38; }
}

@keyframes particleFloatC {
    0% { transform: translate3d(0, 0, 0) scale(1) rotate(0deg); opacity: 0.32; }
    20% { transform: translate3d(50px, 18px, 0) scale(1.1) rotate(8deg); opacity: 0.82; }
    45% { transform: translate3d(-35px, -48px, 0) scale(1.22) rotate(-6deg); opacity: 0.92; }
    70% { transform: translate3d(18px, 36px, 0) scale(1.06) rotate(3deg); opacity: 0.55; }
    100% { transform: translate3d(-45px, -22px, 0) scale(1) rotate(0deg); opacity: 0.42; }
}

</style>

""", unsafe_allow_html=True)

st.markdown(_particle_background_html(), unsafe_allow_html=True)

# =========================

# 🚀 HEADER

# =========================

st.markdown("""

<h1>
🚀 <span style="color:#22d3ee;font-weight:700;">AI CI/CD</span>
<span style="color:#a5b4fc;font-weight:700;">Optimizer</span>
</h1>
""", unsafe_allow_html=True)

# =========================

# RUN BUTTON

# =========================

if st.button("⚡ Run Auto Optimization"):

    with st.spinner("Optimizing pipeline..."):
        res = requests.get(f"{BASE_URL}/auto_run")
        data = res.json()

        if "summary" not in data:
            st.error(f"Backend Error: {data}")
            st.stop()

    # ✅ EVERYTHING BELOW MUST BE INDENTED

    # =========================
    # SUMMARY
    # =========================
    st.subheader("📊 Optimization Summary")

    before = data["summary"]["before"]
    after = data["summary"]["after"]
    improvement = data["summary"]["improvement"]

    col1, col2, col3 = st.columns(3)

    col1.metric("Build Time (Before)", before["build_time"])
    col2.metric("Build Time (After)", after["build_time"], 
                delta=f"-{improvement['time_reduction']}")

    col3.metric("Success Rate", after["success_rate"], 
                delta=f"+{improvement['success_rate_gain']}")

    st.success(f"⚡ Time Reduced by {improvement['time_reduction_pct']}%")

    # =========================
    # ACTIONS TABLE
    # =========================
    st.subheader("🧠 Actions Taken")

    df = pd.DataFrame(data["actions_taken"])
    st.dataframe(df, use_container_width=True)
    # =========================
    # BUILD TIME CHART
    # =========================
    st.subheader("📈 Build Time Trend")

    chart_data = df[["build_time"]]
    st.line_chart(chart_data)

    # =========================
    # SCORE
    # =========================
    st.subheader("🏆 Performance Score")

    score = data["score"]

    st.write(f"**Total Reward:** {score['total_reward']}")
    st.write(f"**Steps:** {score['steps']}")
    st.write(f"**Avg Reward:** {score['avg_reward']}")

    st.write(f"**Confidence Score:** {data['confidence_score']}")

    # =========================
    # REWARD GRAPH
    # =========================
    st.subheader("📈 Reward Progression")

    rewards = [step["reward"] for step in data["actions_taken"]]
    steps = list(range(1, len(rewards) + 1))

    df_rewards = pd.DataFrame({
        "Step": steps,
        "Reward": rewards
    })

    st.line_chart(df_rewards.set_index("Step"))

    # =========================
    # AI EXPLANATION
    # =========================
    st.subheader("🧠 AI Explanation")

    try:
        res = requests.get(f"{BASE_URL}/explain", timeout=5)
        explain = res.json()

        if "action" not in explain:
            st.error(f"Explain Error: {explain}")
        else:
            st.success("AI Decision Insight")

            st.write(f"**Recommended Action:** {explain['action']}")
            st.write(f"**Reason:** {explain['reason']}")
            st.write(f"**Impact:** {explain['impact']}")
            st.write(f"**Confidence:** {explain['confidence']}")

    except Exception as e:
        st.error(f"Explain failed: {e}")

    # =========================
    # CUMULATIVE REWARD
    # =========================
    st.subheader("📊 Cumulative Reward")

    cumulative = []
    total = 0
    for r in rewards:
        total += r
        cumulative.append(total)

    df_cum = pd.DataFrame({
        "Step": steps,
        "Cumulative Reward": cumulative
    })

    st.line_chart(df_cum.set_index("Step"))
