import streamlit as st
from app.config import DEFAULT_TEMPERATURE
from app.core.restaurant import RestaurantGenerator

# PAGE CONFIG 
st.set_page_config(
    page_title="MenuCraft AI",
    page_icon="🍽️",
    layout="wide"
)

#  CSS 
st.markdown("""
<style>

/* Typography */
.main-title {
    font-size: 34px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 4px;
}
.subtitle {
    text-align: center;
    color: #64748b;
    margin-bottom: 18px;
}

/* Cards */
.success-pill {
    background: #ecfeff;
    color: #0369a1;
    padding: 8px 16px;
    border-radius: 999px;
    font-weight: 600;
    display: inline-block;
    margin-bottom: 14px;
}

.restaurant-card {
    background: #ffffff;
    padding: 16px 20px;
    border-radius: 14px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.06);
    margin-bottom: 14px;
}

.menu-title {
    font-size: 18px;
    font-weight: 700;
    margin: 14px 0 8px;
}

.menu-card {
    padding: 10px 12px;
    border-radius: 10px;
    background: #f8fafc;
    border-left: 4px solid #38bdf8;
    font-weight: 600;
    margin-bottom: 8px;
}

/* BOOM Animation */
@keyframes boomPop {
    0% {
        transform: scale(0.6);
        opacity: 0;
    }
    60% {
        transform: scale(1.15);
        opacity: 1;
    }
    100% {
        transform: scale(1);
    }
}

.boom {
    text-align: center;
    font-size: 26px;
    font-weight: 800;
    margin-bottom: 10px;
    animation: boomPop 0.6s ease-out;
}

.fade {
    animation: fadeUp 0.4s ease-out;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
}

</style>
""", unsafe_allow_html=True)

#  HEADER 
st.markdown("<div class='main-title'>🍽️ MenuCraft AI</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Smart Restaurant & Menu Generator</div>", unsafe_allow_html=True)

# SIDEBAR 
st.sidebar.header("🍳 Kitchen Settings")

cuisine = st.sidebar.selectbox(
    "Select Cuisine",
    ["Pakistani", "Italian", "Chinese", "Indian", "Mexican", "Japanese"]
)

#  ACTION 
if st.sidebar.button("✨ Generate Restaurant"):
    with st.spinner("Designing your restaurant..."):
        generator = RestaurantGenerator(temperature=DEFAULT_TEMPERATURE)
        result = generator.generate(cuisine)

    # 🎊 BOOM animation
    st.markdown("""
    <div class="boom">🎊 BOOM! 🎊</div>
    <div class="success-pill fade">Your Restaurant is Ready</div>
    """, unsafe_allow_html=True)

    # Restaurant Card
    st.markdown(f"""
    <div class="restaurant-card fade">
        <h3 style="margin:0">{result["restaurant_name"]}</h3>
        <p style="margin:4px 0;color:#64748b">{result["tagline"]}</p>
    </div>
    """, unsafe_allow_html=True)

    # Menu
    st.markdown("<div class='menu-title'>📋 Signature Menu</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    for i, item in enumerate(result["menu"]):
        with col1 if i % 2 == 0 else col2:
            st.markdown(
                f"<div class='menu-card fade'>🍽️ {item}</div>",
                unsafe_allow_html=True
            )
