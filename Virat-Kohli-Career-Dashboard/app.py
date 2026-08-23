import streamlit as st
import pandas as pd
import plotly.express as px

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Virat Kohli Career Dashboard",
    page_icon="🏏",
    layout="wide"
)

# =========================================================
# CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080808, #111827, #172554);
    color: white;
}

.block-container {
    padding-top: 2rem;
}

h1 {
    color: white !important;
    font-size: 45px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: white !important;
}

p {
    color: #d1d5db;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
    padding: 20px;
    border-radius: 15px;
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}

[data-testid="stMetricLabel"] {
    color: #d1d5db !important;
}

[data-testid="stSidebar"] {
    background: #080808;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

hr {
    border-color: rgba(255,255,255,0.2);
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# CAREER DATA
# =========================================================

career = pd.DataFrame({
    "Year": [
        2008, 2009, 2010, 2011, 2012,
        2013, 2014, 2015, 2016, 2017,
        2018, 2019, 2020, 2021, 2022,
        2023, 2024, 2025, 2026
    ],

    "Matches": [
        5, 21, 28, 37, 40,
        43, 58, 44, 40, 46,
        37, 44, 22, 32, 38,
        35, 27, 25, 20
    ],

    "Runs": [
        165, 325, 995, 1285, 2186,
        1268, 2286, 1750, 2595, 2818,
        2735, 2455, 842, 964, 1604,
        2048, 655, 1350, 675
    ],

    "Centuries": [
        0, 1, 2, 4, 5,
        4, 7, 4, 7, 6,
        6, 5, 0, 1, 2,
        8, 1, 4, 3
    ]
})

# =========================================================
# FORMAT DATA
# =========================================================

format_data = pd.DataFrame({
    "Format": ["Test", "ODI", "T20I", "IPL"],
    "Matches": [123, 314, 125, 283],
    "Runs": [9230, 14941, 4188, 9336],
    "Centuries": [30, 54, 1, 9]
})

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown("## 🏏 VK CAREER")
st.sidebar.caption("2008 — 2026")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Dashboard",
    [
        "🏠 Career Overview",
        "📅 Year-wise Performance",
        "🏏 Format Analysis",
        "🕐 Career Timeline"
    ]
)

# =========================================================
# HEADER
# =========================================================

col1, col2 = st.columns([1, 4])

with col1:
    st.image(
        "assets/virat_kohli.jpg",
        width=220
    )

with col2:
    st.title("Virat Kohli")
    st.subheader("🏏 Career Performance Dashboard")
    st.write(
        "A visual analysis of Virat Kohli's cricket career "
        "from 2008 to 2026."
    )

st.divider()

# =========================================================
# CAREER OVERVIEW
# =========================================================

if page == "🏠 Career Overview":

    st.header("📊 Career Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🏏 International Matches",
            "562"
        )

    with col2:
        st.metric(
            "🔥 International Runs",
            "28,359"
        )

    with col3:
        st.metric(
            "💯 International 100s",
            "85"
        )

    with col4:
        st.metric(
            "🏆 IPL Runs",
            "9,336"
        )

    st.divider()

    # Career runs chart

    st.subheader("📈 Year-wise Runs")

    fig = px.line(
        career,
        x="Year",
        y="Runs",
        markers=True,
        title="Virat Kohli - Runs by Year"
    )

    fig.update_layout(
        template="plotly_dark",
        xaxis_title="Year",
        yaxis_title="Runs"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Highlights

    st.subheader("⭐ Career Highlights")

    h1, h2, h3 = st.columns(3)

    with h1:
        st.info(
            "🏆 **2008**\n\n"
            "Under-19 World Cup winning captain"
        )

    with h2:
        st.success(
            "💯 **ODI Career**\n\n"
            "54 ODI centuries"
        )

    with h3:
        st.warning(
            "👑 **RCB**\n\n"
            "Long-standing RCB player"
        )

# =========================================================
# YEAR-WISE PERFORMANCE
# =========================================================

elif page == "📅 Year-wise Performance":

    st.header("📅 Year-wise Career Performance")

    start_year, end_year = st.slider(
        "Select Career Period",
        min_value=2008,
        max_value=2026,
        value=(2008, 2026)
    )

    filtered = career[
        (career["Year"] >= start_year)
        &
        (career["Year"] <= end_year)
    ]

    # Total values for selected period

    total_runs = filtered["Runs"].sum()
    total_matches = filtered["Matches"].sum()
    total_centuries = filtered["Centuries"].sum()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Matches",
            total_matches
        )

    with c2:
        st.metric(
            "Runs",
            total_runs
        )

    with c3:
        st.metric(
            "Centuries",
            total_centuries
        )

    st.divider()

    # Runs chart

    col1, col2 = st.columns(2)

    with col1:

        fig1 = px.bar(
            filtered,
            x="Year",
            y="Runs",
            title="🔥 Runs by Year"
        )

        fig1.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:

        fig2 = px.bar(
            filtered,
            x="Year",
            y="Centuries",
            title="💯 Centuries by Year"
        )

        fig2.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    # Matches chart

    fig3 = px.line(
        filtered,
        x="Year",
        y="Matches",
        markers=True,
        title="🏏 Matches by Year"
    )

    fig3.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.subheader("📋 Year-wise Statistics")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# FORMAT ANALYSIS
# =========================================================

elif page == "🏏 Format Analysis":

    st.header("🏏 Format-wise Career Analysis")

    selected_format = st.selectbox(
        "Select Cricket Format",
        [
            "All Formats",
            "Test",
            "ODI",
            "T20I",
            "IPL"
        ]
    )

    if selected_format == "All Formats":

        st.subheader("📊 All Format Comparison")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Matches",
                format_data["Matches"].sum()
            )

        with col2:
            st.metric(
                "Total Runs",
                format_data["Runs"].sum()
            )

        with col3:
            st.metric(
                "Total Centuries",
                format_data["Centuries"].sum()
            )

        fig = px.bar(
            format_data,
            x="Format",
            y="Runs",
            text="Runs",
            title="🔥 Runs by Format"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        fig.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        selected = format_data[
            format_data["Format"] == selected_format
        ].iloc[0]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "🏏 Matches",
                int(selected["Matches"])
            )

        with col2:
            st.metric(
                "🔥 Runs",
                int(selected["Runs"])
            )

        with col3:
            st.metric(
                "💯 Centuries",
                int(selected["Centuries"])
            )

        st.divider()

        comparison = pd.DataFrame({
            "Metric": [
                "Matches",
                "Runs",
                "Centuries"
            ],
            "Value": [
                selected["Matches"],
                selected["Runs"],
                selected["Centuries"]
            ]
        })

        fig = px.bar(
            comparison,
            x="Metric",
            y="Value",
            text="Value",
            title=f"{selected_format} Career Statistics"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        fig.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("📋 Format Statistics")

    st.dataframe(
        format_data,
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# CAREER TIMELINE
# =========================================================

elif page == "🕐 Career Timeline":

    st.header("🕐 Virat Kohli Career Timeline")

    timeline = [
        (
            "2008",
            "🇮🇳 ODI Debut",
            "Started international career for India."
        ),
        (
            "2008",
            "🏆 U-19 World Cup",
            "Led India to the Under-19 World Cup title."
        ),
        (
            "2010",
            "🏏 T20I Debut",
            "Made his T20I debut for India."
        ),
        (
            "2011",
            "🏏 Test Debut",
            "Made his Test debut."
        ),
        (
            "2012",
            "💯 Breakthrough",
            "Established himself as a major international batter."
        ),
        (
            "2016",
            "🔥 Record Year",
            "One of his most dominant batting periods."
        ),
        (
            "2017",
            "👑 Captaincy Era",
            "Became one of India's leading cricket captains."
        ),
        (
            "2018",
            "🌍 Overseas Success",
            "Produced outstanding international performances."
        ),
        (
            "2022",
            "💯 Return to Form",
            "Returned to international century-scoring form."
        ),
        (
            "2023",
            "🏆 World Cup",
            "Outstanding ODI World Cup campaign."
        ),
        (
            "2024",
            "🏆 T20 World Cup",
            "India won the T20 World Cup."
        ),
        (
            "2024",
            "👋 T20I Retirement",
            "Retired from T20I cricket."
        ),
        (
            "2025",
            "👋 Test Retirement",
            "Retired from Test cricket."
        ),
        (
            "2025",
            "🏆 Champions Trophy",
            "India won the Champions Trophy."
        ),
        (
            "2026",
            "🏏 ODI Career",
            "Continues his ODI career."
        )
    ]

    for year, title, description in timeline:

        st.markdown(
            f"""
            <div style="
                background:rgba(255,255,255,0.07);
                padding:18px;
                margin:10px 0;
                border-radius:12px;
                border-left:5px solid #ffffff;
            ">

            <h3>{year} — {title}</h3>

            <p>{description}</p>

            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("📋 Career Dataset")

    st.dataframe(
        career,
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "🏏 Virat Kohli Career Dashboard | "
    "Data visualization project | 2008–2026"
)