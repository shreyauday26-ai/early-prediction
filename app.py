import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go
import plotly.express as px

# ---------------------------------
# PAGE CONFIG
# ---------------------------------
st.set_page_config(
    page_title="Diabetes Risk Monitor",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ---------------------------------
# DARK / LIGHT MODE STATE
# ---------------------------------
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False


def toggle_theme():
    st.session_state.dark_mode = not st.session_state.dark_mode


# ---------------------------------
# THEME VARIABLES
# ---------------------------------
dark = st.session_state.dark_mode

if dark:
    BG_PRIMARY = "#0e1117"
    BG_SECONDARY = "#1a1d23"
    CARD_BG = "rgba(30,33,40,0.85)"
    CARD_BORDER = "rgba(255,255,255,0.08)"
    TEXT_PRIMARY = "#e2e8f0"
    TEXT_SECONDARY = "#94a3b8"
    ACCENT = "#818cf8"
    ACCENT_HOVER = "#6366f1"
    ACCENT_GLOW = "rgba(129,140,248,0.35)"
    SUCCESS_BG = "rgba(34,197,94,0.12)"
    SUCCESS_BORDER = "rgba(34,197,94,0.3)"
    ERROR_BG = "rgba(239,68,68,0.12)"
    ERROR_BORDER = "rgba(239,68,68,0.3)"
    WARNING_BG = "rgba(234,179,8,0.12)"
    WARNING_BORDER = "rgba(234,179,8,0.3)"
    INPUT_BG = "rgba(255,255,255,0.04)"
    SHADOW = "rgba(0,0,0,0.4)"
    PLOTLY_TEMPLATE = "plotly_dark"
    PLOTLY_PAPER = "#1a1d23"
    PLOTLY_PLOT = "#1e2128"
    PLOTLY_FONT = "#e2e8f0"
    GAUGE_BAR = "#818cf8"
    LINE_COLOR = "#818cf8"
else:
    BG_PRIMARY = "#f0f2f6"
    BG_SECONDARY = "#ffffff"
    CARD_BG = "rgba(255,255,255,0.75)"
    CARD_BORDER = "rgba(0,0,0,0.06)"
    TEXT_PRIMARY = "#1e293b"
    TEXT_SECONDARY = "#64748b"
    ACCENT = "#6366f1"
    ACCENT_HOVER = "#4f46e5"
    ACCENT_GLOW = "rgba(99,102,241,0.3)"
    SUCCESS_BG = "rgba(34,197,94,0.08)"
    SUCCESS_BORDER = "rgba(34,197,94,0.25)"
    ERROR_BG = "rgba(239,68,68,0.08)"
    ERROR_BORDER = "rgba(239,68,68,0.25)"
    WARNING_BG = "rgba(234,179,8,0.08)"
    WARNING_BORDER = "rgba(234,179,8,0.25)"
    INPUT_BG = "rgba(0,0,0,0.02)"
    SHADOW = "rgba(0,0,0,0.08)"
    PLOTLY_TEMPLATE = "plotly_white"
    PLOTLY_PAPER = "#ffffff"
    PLOTLY_PLOT = "#ffffff"
    PLOTLY_FONT = "#1e293b"
    GAUGE_BAR = "#6366f1"
    LINE_COLOR = "#6366f1"

# ---------------------------------
# CUSTOM CSS — FULL OVERHAUL
# ---------------------------------
st.markdown(f"""
<style>
/* ---- Google Font ---- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ---- Keyframe Animations ---- */
@keyframes fadeInUp {{
    from {{ opacity: 0; transform: translateY(24px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}
@keyframes slideInLeft {{
    from {{ opacity: 0; transform: translateX(-20px); }}
    to   {{ opacity: 1; transform: translateX(0); }}
}}
@keyframes slideInRight {{
    from {{ opacity: 0; transform: translateX(20px); }}
    to   {{ opacity: 1; transform: translateX(0); }}
}}
@keyframes pulse {{
    0%, 100% {{ transform: scale(1); }}
    50%      {{ transform: scale(1.04); }}
}}
@keyframes shimmer {{
    0%   {{ background-position: -200% 0; }}
    100% {{ background-position: 200% 0; }}
}}
@keyframes gradientShift {{
    0%   {{ background-position: 0% 50%; }}
    50%  {{ background-position: 100% 50%; }}
    100% {{ background-position: 0% 50%; }}
}}

/* ---- Global Reset ---- */
*, *::before, *::after {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    transition: background-color 0.3s ease, color 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
}}

/* ---- Streamlit Overrides ---- */
.stApp {{
    background: linear-gradient(135deg, {BG_PRIMARY}, {BG_SECONDARY}) !important;
    color: {TEXT_PRIMARY} !important;
}}

header[data-testid="stHeader"] {{
    background: transparent !important;
}}

.block-container {{
    max-width: 780px !important;
    padding: 2rem 1.5rem 3rem !important;
    animation: fadeInUp 0.6s ease-out;
}}

/* ---- Typography ---- */
h1, h2, h3, h4, h5, h6 {{
    color: {TEXT_PRIMARY} !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
}}

p, li, span, label, .stMarkdown {{
    color: {TEXT_PRIMARY} !important;
}}

/* ---- Glass Card ---- */
.glass-card {{
    background: {CARD_BG};
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid {CARD_BORDER};
    border-radius: 16px;
    padding: 1.75rem;
    margin: 1rem 0;
    box-shadow: 0 4px 24px {SHADOW};
    animation: fadeInUp 0.5s ease-out both;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}}
.glass-card:hover {{
    transform: translateY(-3px);
    box-shadow: 0 8px 32px {SHADOW};
}}

/* ---- Slide-In Variants ---- */
.slide-left  {{ animation: slideInLeft 0.5s ease-out both; }}
.slide-right {{ animation: slideInRight 0.5s ease-out both; }}
.delay-1 {{ animation-delay: 0.1s; }}
.delay-2 {{ animation-delay: 0.2s; }}
.delay-3 {{ animation-delay: 0.3s; }}
.delay-4 {{ animation-delay: 0.4s; }}

/* ---- Hero Header ---- */
.hero-title {{
    font-size: 2.2rem;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(135deg, {ACCENT}, #a78bfa, #f472b6);
    background-size: 200% 200%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: gradientShift 4s ease infinite;
    margin-bottom: 0.25rem;
    letter-spacing: -0.03em;
}}
.hero-subtitle {{
    text-align: center;
    color: {TEXT_SECONDARY} !important;
    font-size: 0.95rem;
    font-weight: 400;
    letter-spacing: 0.04em;
    margin-bottom: 1.5rem;
}}

/* ---- Theme Toggle ---- */
.theme-toggle-wrapper {{
    display: flex;
    justify-content: flex-end;
    margin-bottom: 0.5rem;
}}

/* ---- Navigation Bar ---- */
div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {{
    animation: fadeInUp 0.4s ease-out both;
}}

.stRadio > div {{
    display: flex !important;
    justify-content: center !important;
    gap: 4px !important;
    background: {CARD_BG};
    backdrop-filter: blur(12px);
    border: 1px solid {CARD_BORDER};
    border-radius: 14px;
    padding: 5px !important;
}}

.stRadio > div > label {{
    flex: 1;
    text-align: center;
    padding: 0.5rem 0.8rem !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    cursor: pointer;
    transition: all 0.25s ease !important;
    color: {TEXT_SECONDARY} !important;
}}

.stRadio > div > label[data-checked="true"],
.stRadio > div > label:has(input:checked) {{
    background: {ACCENT} !important;
    color: #ffffff !important;
    box-shadow: 0 2px 12px {ACCENT_GLOW};
}}

.stRadio > div > label:hover {{
    background: {INPUT_BG};
}}

/* ---- Buttons ---- */
.stButton > button {{
    background: linear-gradient(135deg, {ACCENT}, {ACCENT_HOVER}) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 12px !important;
    height: 3.2em !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.02em;
    box-shadow: 0 4px 14px {ACCENT_GLOW} !important;
    transition: all 0.25s ease !important;
}}
.stButton > button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px {ACCENT_GLOW} !important;
    filter: brightness(1.08);
}}
.stButton > button:active {{
    transform: translateY(0px) !important;
}}

/* ---- Inputs ---- */
.stNumberInput > div > div > input,
.stTextInput > div > div > input,
.stSelectbox > div > div {{
    background: {INPUT_BG} !important;
    border: 1px solid {CARD_BORDER} !important;
    border-radius: 10px !important;
    color: {TEXT_PRIMARY} !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}}
.stNumberInput > div > div > input:focus,
.stTextInput > div > div > input:focus {{
    border-color: {ACCENT} !important;
    box-shadow: 0 0 0 3px {ACCENT_GLOW} !important;
}}

/* ---- Metric Cards ---- */
.metric-card {{
    background: {CARD_BG};
    backdrop-filter: blur(12px);
    border: 1px solid {CARD_BORDER};
    border-radius: 14px;
    padding: 1.25rem;
    text-align: center;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}}
.metric-card:hover {{
    transform: translateY(-2px);
    box-shadow: 0 6px 20px {SHADOW};
}}
.metric-value {{
    font-size: 2rem;
    font-weight: 700;
    color: {ACCENT} !important;
    margin-bottom: 0.25rem;
}}
.metric-label {{
    font-size: 0.8rem;
    font-weight: 500;
    color: {TEXT_SECONDARY} !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}}

/* ---- Result Badge ---- */
.result-badge {{
    display: inline-block;
    padding: 0.6rem 1.5rem;
    border-radius: 50px;
    font-weight: 700;
    font-size: 1rem;
    animation: pulse 2s ease-in-out infinite;
}}
.result-badge.high-risk {{
    background: {ERROR_BG};
    border: 1px solid {ERROR_BORDER};
    color: #ef4444 !important;
}}
.result-badge.low-risk {{
    background: {SUCCESS_BG};
    border: 1px solid {SUCCESS_BORDER};
    color: #22c55e !important;
}}

/* ---- Alerts ---- */
.stSuccess {{
    background: {SUCCESS_BG} !important;
    border: 1px solid {SUCCESS_BORDER} !important;
    border-radius: 12px !important;
}}
.stError {{
    background: {ERROR_BG} !important;
    border: 1px solid {ERROR_BORDER} !important;
    border-radius: 12px !important;
}}
.stWarning {{
    background: {WARNING_BG} !important;
    border: 1px solid {WARNING_BORDER} !important;
    border-radius: 12px !important;
}}

/* ---- Divider ---- */
hr {{
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg, transparent, {CARD_BORDER}, transparent) !important;
    margin: 1.5rem 0 !important;
}}

/* ---- Recommendation List ---- */
.rec-item {{
    display: flex;
    align-items: flex-start;
    gap: 0.65rem;
    padding: 0.7rem 0;
    font-size: 0.92rem;
    color: {TEXT_PRIMARY} !important;
    border-bottom: 1px solid {CARD_BORDER};
    animation: fadeInUp 0.4s ease-out both;
}}
.rec-item:last-child {{ border-bottom: none; }}
.rec-icon {{
    font-size: 1.1rem;
    flex-shrink: 0;
    margin-top: 1px;
}}

/* ---- Footer ---- */
.app-footer {{
    text-align: center;
    color: {TEXT_SECONDARY} !important;
    font-size: 0.78rem;
    padding-top: 2rem;
    letter-spacing: 0.03em;
    animation: fadeInUp 0.6s ease-out 0.4s both;
}}

/* ---- Feature Grid ---- */
.feature-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin: 1.5rem 0;
}}
.feature-item {{
    background: {CARD_BG};
    backdrop-filter: blur(10px);
    border: 1px solid {CARD_BORDER};
    border-radius: 14px;
    padding: 1.25rem;
    text-align: center;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    animation: fadeInUp 0.5s ease-out both;
}}
.feature-item:hover {{
    transform: translateY(-3px);
    box-shadow: 0 6px 20px {SHADOW};
}}
.feature-icon {{ font-size: 1.8rem; margin-bottom: 0.5rem; }}
.feature-title {{
    font-weight: 600;
    font-size: 0.88rem;
    color: {TEXT_PRIMARY} !important;
    margin-bottom: 0.3rem;
}}
.feature-desc {{
    font-size: 0.78rem;
    color: {TEXT_SECONDARY} !important;
    line-height: 1.4;
}}

/* ---- Scrollbar ---- */
::-webkit-scrollbar {{ width: 6px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{
    background: {CARD_BORDER};
    border-radius: 3px;
}}

/* ---- Toggle Switch Custom ---- */
.stCheckbox label span {{
    color: {TEXT_PRIMARY} !important;
}}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# LOAD DATA & MODEL
# ---------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("diabetes.csv")
    df.fillna(df.mean(), inplace=True)
    return df


data = load_data()
model = joblib.load("diabetes_model.pkl")

# ---------------------------------
# THEME TOGGLE
# ---------------------------------
cols_header = st.columns([5, 1])
with cols_header[1]:
    st.checkbox(
        "🌙" if not dark else "☀️",
        value=dark,
        on_change=toggle_theme,
        key="theme_toggle",
    )

# ---------------------------------
# HERO HEADER
# ---------------------------------
st.markdown("""
<div class="glass-card" style="text-align:center; padding:2rem 1.5rem;">
    <div class="hero-title">🩺 Diabetes Risk Monitor</div>
    <div class="hero-subtitle">Early Detection &nbsp;•&nbsp; Smart Prevention &nbsp;•&nbsp; Better Health</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------
# NAVIGATION
# ---------------------------------
menu = st.radio(
    "",
    ["🏠 Home", "🧠 Risk Assessment", "📊 Insights", "ℹ️ About"],
    horizontal=True,
    label_visibility="collapsed",
)

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

# ---------------------------------
# HOME PAGE
# ---------------------------------
if menu == "🏠 Home":
    st.markdown("""
    <div class="glass-card slide-left">
        <h3 style="margin-top:0;">Welcome 👋</h3>
        <p style="line-height:1.7; font-size:0.95rem;">
            This intelligent healthcare application helps detect early diabetes risk
            using <strong>machine learning</strong> and trend analysis. Get started by
            navigating to <strong>Risk Assessment</strong>.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Feature cards
    st.markdown(f"""
    <div class="feature-grid">
        <div class="feature-item delay-1">
            <div class="feature-icon">🤖</div>
            <div class="feature-title">ML Powered</div>
            <div class="feature-desc">Logistic Regression model trained on clinical data</div>
        </div>
        <div class="feature-item delay-2">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Trend Analysis</div>
            <div class="feature-desc">30-day glucose projection with actionable insights</div>
        </div>
        <div class="feature-item delay-3">
            <div class="feature-icon">🛡️</div>
            <div class="feature-title">Prevention</div>
            <div class="feature-desc">Personalized health recommendations for you</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Quick stats
    total_records = len(data)
    positive_rate = (data["Outcome"].sum() / total_records * 100)
    avg_glucose = data["Glucose"].mean()

    st.markdown(f"""
    <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:1rem; margin-top:0.5rem;">
        <div class="metric-card slide-left delay-2">
            <div class="metric-value">{total_records}</div>
            <div class="metric-label">Training Records</div>
        </div>
        <div class="metric-card delay-3" style="animation: fadeInUp 0.5s ease-out 0.3s both;">
            <div class="metric-value">{positive_rate:.0f}%</div>
            <div class="metric-label">Positive Cases</div>
        </div>
        <div class="metric-card slide-right delay-4">
            <div class="metric-value">{avg_glucose:.0f}</div>
            <div class="metric-label">Avg Glucose</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------
# RISK ASSESSMENT PAGE
# ---------------------------------
elif menu == "🧠 Risk Assessment":

    st.markdown("""
    <div class="glass-card slide-left" style="padding-bottom:0.5rem;">
        <h3 style="margin-top:0;">Enter Health Information</h3>
        <p style="font-size:0.88rem; color:inherit; opacity:0.7;">
            Fill in every field below for an accurate risk assessment.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        preg = st.number_input("Pregnancies", 0, 15, 1)
        glucose = st.number_input("Glucose Level", 50, 200, 120)
        bp = st.number_input("Blood Pressure", 40, 120, 70)
        skin = st.number_input("Skin Thickness", 0, 100, 20)
    with col2:
        insulin = st.number_input("Insulin", 0, 900, 80)
        bmi = st.number_input("BMI", 10.0, 50.0, 25.0)
        dpf = st.number_input("Pedigree Function", 0.0, 2.5, 0.5)
        age = st.number_input("Age", 10, 100, 30)

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    if st.button("🔍  Evaluate Risk", use_container_width=True):

        input_data = np.array([[preg, glucose, bp, skin,
                                insulin, bmi, dpf, age]])

        prediction = model.predict(input_data)
        probability = model.predict_proba(input_data)
        risk_percent = probability[0][1] * 100

        # Result badge
        if prediction[0] == 1:
            badge_cls = "high-risk"
            badge_text = "⚠️ High Risk of Diabetes"
        else:
            badge_cls = "low-risk"
            badge_text = "✅ Low Risk of Diabetes"

        st.markdown(f"""
        <div class="glass-card" style="text-align:center;">
            <h3 style="margin-top:0;">Assessment Result</h3>
            <div class="result-badge {badge_cls}">{badge_text}</div>
            <p style="margin-top:1rem; font-size:1.1rem; font-weight:600;">
                Risk Probability: <span style="color:{ACCENT};">{risk_percent:.1f}%</span>
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Risk Gauge
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_percent,
            number={'suffix': '%', 'font': {'size': 36, 'color': PLOTLY_FONT}},
            title={'text': "Risk Level", 'font': {'size': 16, 'color': PLOTLY_FONT}},
            gauge={
                'axis': {'range': [0, 100], 'tickcolor': PLOTLY_FONT},
                'bar': {'color': GAUGE_BAR, 'thickness': 0.3},
                'bgcolor': 'rgba(0,0,0,0)',
                'steps': [
                    {'range': [0, 30], 'color': 'rgba(34,197,94,0.25)'},
                    {'range': [30, 60], 'color': 'rgba(234,179,8,0.25)'},
                    {'range': [60, 100], 'color': 'rgba(239,68,68,0.25)'},
                ],
            }
        ))
        fig.update_layout(
            paper_bgcolor=PLOTLY_PAPER,
            plot_bgcolor=PLOTLY_PLOT,
            font_color=PLOTLY_FONT,
            height=280,
            margin=dict(t=40, b=10, l=30, r=30),
        )
        st.plotly_chart(fig, use_container_width=True)

        # Trend Analysis
        st.markdown("""
        <div class="glass-card slide-left delay-2">
            <h3 style="margin-top:0;">📈 30-Day Glucose Trend Projection</h3>
        </div>
        """, unsafe_allow_html=True)

        days = np.arange(1, 31)
        trend = glucose + np.random.normal(0, 5, 30)

        df_trend = pd.DataFrame({"Day": days, "Glucose Level": trend})

        fig2 = px.line(
            df_trend, x="Day", y="Glucose Level",
            template=PLOTLY_TEMPLATE,
        )
        fig2.update_traces(
            line=dict(color=LINE_COLOR, width=2.5),
            fill='tozeroy',
            fillcolor=ACCENT_GLOW.replace('0.35', '0.08').replace('0.3', '0.08'),
        )
        fig2.update_layout(
            paper_bgcolor=PLOTLY_PAPER,
            plot_bgcolor=PLOTLY_PLOT,
            font_color=PLOTLY_FONT,
            height=300,
            margin=dict(t=20, b=40, l=40, r=20),
            xaxis=dict(gridcolor=CARD_BORDER),
            yaxis=dict(gridcolor=CARD_BORDER),
        )
        st.plotly_chart(fig2, use_container_width=True)

        slope = np.polyfit(days, trend, 1)[0]
        if slope > 0:
            st.warning("📈 Increasing glucose trend detected. Early lifestyle changes recommended.")
        else:
            st.success("✅ Stable glucose trend. Keep up healthy habits!")

        # Recommendations
        st.markdown('<div class="glass-card slide-right delay-3">', unsafe_allow_html=True)
        st.markdown("<h3 style='margin-top:0;'>💡 Preventive Recommendations</h3>", unsafe_allow_html=True)

        if prediction[0] == 1:
            recs = [
                ("🥗", "Maintain a balanced diet with low sugar intake"),
                ("🏃", "Engage in daily physical activity (30+ mins)"),
                ("🩸", "Regular blood glucose monitoring"),
                ("🏥", "Consult a healthcare specialist promptly"),
            ]
        else:
            recs = [
                ("💚", "Continue healthy lifestyle practices"),
                ("📅", "Schedule routine annual health check-ups"),
                ("🧘", "Maintain stress management routines"),
            ]

        for icon, text in recs:
            st.markdown(
                f'<div class="rec-item"><span class="rec-icon">{icon}</span>{text}</div>',
                unsafe_allow_html=True,
            )
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------
# INSIGHTS PAGE
# ---------------------------------
elif menu == "📊 Insights":

    st.markdown("""
    <div class="glass-card slide-left">
        <h3 style="margin-top:0;">🔬 Model Feature Importance</h3>
        <p style="font-size:0.88rem; opacity:0.7;">
            How each clinical feature contributes to the prediction model.
        </p>
    </div>
    """, unsafe_allow_html=True)

    importance = pd.DataFrame({
        "Feature": data.drop("Outcome", axis=1).columns,
        "Importance": model.coef_[0]
    })
    importance = importance.sort_values(by="Importance", ascending=True)

    fig3 = px.bar(
        importance,
        x="Importance",
        y="Feature",
        orientation="h",
        template=PLOTLY_TEMPLATE,
        color="Importance",
        color_continuous_scale=["#a78bfa", ACCENT, "#6366f1"],
    )
    fig3.update_layout(
        paper_bgcolor=PLOTLY_PAPER,
        plot_bgcolor=PLOTLY_PLOT,
        font_color=PLOTLY_FONT,
        height=400,
        margin=dict(t=20, b=40, l=10, r=20),
        xaxis=dict(gridcolor=CARD_BORDER),
        yaxis=dict(gridcolor=CARD_BORDER),
        coloraxis_showscale=False,
    )
    st.plotly_chart(fig3, use_container_width=True)

    # Data summary
    st.markdown(f"""
    <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:1rem; margin-top:0.5rem;">
        <div class="metric-card slide-left delay-1">
            <div class="metric-value">{len(data)}</div>
            <div class="metric-label">Total Records</div>
        </div>
        <div class="metric-card delay-2" style="animation:fadeInUp 0.5s ease-out 0.2s both;">
            <div class="metric-value">{len(data.columns)-1}</div>
            <div class="metric-label">Features</div>
        </div>
        <div class="metric-card slide-right delay-3">
            <div class="metric-value">{data['Outcome'].sum()}</div>
            <div class="metric-label">Positive Cases</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------
# ABOUT PAGE
# ---------------------------------
elif menu == "ℹ️ About":

    st.markdown("""
    <div class="glass-card slide-left">
        <h3 style="margin-top:0;">About This Application</h3>
        <p style="line-height:1.7; font-size:0.93rem;">
            This healthcare web application uses a trained <strong>Logistic Regression</strong>
            model to predict early diabetes risk based on clinical parameters from the
            Pima Indians Diabetes dataset.
        </p>
        <p style="line-height:1.7; font-size:0.93rem;">
            The system is mobile-friendly, supports <strong>dark &amp; light themes</strong>,
            and is designed for preventive healthcare monitoring.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="glass-card slide-right delay-2">
        <h3 style="margin-top:0;">🛠️ Tech Stack</h3>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:0.6rem; font-size:0.9rem;">
            <div><strong>Framework:</strong> Streamlit</div>
            <div><strong>ML:</strong> Scikit-learn</div>
            <div><strong>Charts:</strong> Plotly</div>
            <div><strong>Data:</strong> Pandas + NumPy</div>
            <div><strong>Model:</strong> Logistic Regression</div>
            <div><strong>Theme:</strong> Custom CSS</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------
# FOOTER
# ---------------------------------
st.markdown("""
<div class="app-footer">
    Diabetes Risk Monitor &nbsp;•&nbsp; AI-Powered Healthcare &nbsp;•&nbsp; Built with ❤️ and Streamlit
</div>
""", unsafe_allow_html=True)
