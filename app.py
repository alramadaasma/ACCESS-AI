
import streamlit as st
import pandas as pd
import altair as alt
from html import escape

# =====================================
# ACCESS AI - PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="ACCESS AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# ACCESS AI - COMPLETE DARK THEME
# =====================================

st.markdown("""
<style>

/* Main Background */

html, body {
    background-color: #0B1020 !important;
}

.stApp {
    background-color: #0B1020 !important;
    color: #F8FAFC;
}

[data-testid="stAppViewContainer"] {
    background-color: #0B1020 !important;
}

/* TOP HEADER - REMOVE WHITE COLOR */

[data-testid="stHeader"] {
    background-color: #0B1020 !important;
    color: #F8FAFC !important;
}

[data-testid="stToolbar"] {
    background-color: #0B1020 !important;
    color: #F8FAFC !important;
}

[data-testid="stHeader"] button {
    color: #F8FAFC !important;
}

[data-testid="stHeader"] svg {
    fill: none;
    stroke: #F8FAFC;
}

[data-testid="stDecoration"] {
    display: none !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #151B30 !important;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

/* Titles and Text */

h1, h2, h3 {
    color: #FFFFFF !important;
}

[data-testid="stMain"] p,
[data-testid="stMain"] label {
    color: #E2E8F0;
}

/* Remove White Divider Lines */

hr,
[data-testid="stDivider"] {
    display: none !important;
}

/* Statistic Cards */

[data-testid="stMetric"] {
    background-color: #1C2540;
    border: 1px solid #334155;
    padding: 22px;
    border-radius: 16px;
}

[data-testid="stMetricValue"] {
    color: #C4B5FD;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

/* Purple Buttons */

div.stButton > button {
    background-color: #7C3AED;
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    font-weight: 600;
    padding: 10px 24px;
}

div.stButton > button:hover {
    background-color: #6D28D9;
    color: #FFFFFF;
    border: none;
}

/* Input Fields */

div[data-baseweb="input"],
div[data-baseweb="input"] input {
    background-color: #18223A;
    color: #FFFFFF;
    border-radius: 10px;
}

div[data-baseweb="input"] input::placeholder {
    color: #94A3B8;
}

div[data-baseweb="select"] > div {
    background-color: #18223A;
    color: #FFFFFF;
}

/* Custom Header */

.access-header {
    background: linear-gradient(
        120deg,
        #18213D,
        #27204B
    );
    border: 1px solid #37365A;
    border-radius: 20px;
    padding: 28px;
    margin-bottom: 26px;
}

.access-header h1 {
    margin: 0;
    color: #FFFFFF;
}

.access-subtitle {
    color: #B8C4DB;
    font-size: 16px;
    margin-top: 10px;
}

/* Captions */

[data-testid="stCaptionContainer"] {
    color: #94A3B8;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("🛡️ ACCESS AI")
st.sidebar.caption("Login Anomaly Detection")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analyze Login",
        "Login Activity",
        "Security Alerts"
    ]
)

st.sidebar.markdown(
    "Cybersecurity Educational Project"
)

# =====================================
# SAMPLE LOGIN DATA
# =====================================

logins = [
    {
        "User": "Ahmed",
        "Failed Attempts": 1,
        "Login Hour": 10
    },
    {
        "User": "Sara",
        "Failed Attempts": 7,
        "Login Hour": 3
    },
    {
        "User": "Ali",
        "Failed Attempts": 2,
        "Login Hour": 14
    },
    {
        "User": "Nora",
        "Failed Attempts": 6,
        "Login Hour": 2
    }
]

# =====================================
# RISK CLASSIFICATION
# =====================================

def calculate_risk(failed, hour):

    if failed >= 5 and hour < 5:
        return "High"

    elif failed >= 5 or hour < 5:
        return "Medium"

    return "Low"


df = pd.DataFrame(logins)

df["Risk Level"] = df.apply(
    lambda row: calculate_risk(
        row["Failed Attempts"],
        row["Login Hour"]
    ),
    axis=1
)

total = len(df)

low = int(
    (df["Risk Level"] == "Low").sum()
)

medium = int(
    (df["Risk Level"] == "Medium").sum()
)

high = int(
    (df["Risk Level"] == "High").sum()
)

# =====================================
# DARK TABLE FUNCTION
# =====================================

def show_dark_table(data):

    if data.empty:
        st.info("No records found.")
        return

    rows_html = ""

    for _, row in data.iterrows():

        user = escape(str(row["User"]))
        failed = int(row["Failed Attempts"])
        hour = int(row["Login Hour"])
        risk = str(row["Risk Level"])

        risk_color = {
            "Low": "#86EFAC",
            "Medium": "#FCD34D",
            "High": "#FCA5A5"
        }.get(risk, "#FFFFFF")

        rows_html += (
            f"<tr>"
            f"<td>{user}</td>"
            f"<td>{failed}</td>"
            f"<td>{hour:02d}:00</td>"
            f"<td style='color:{risk_color};"
            f"font-weight:700'>{escape(risk)}</td>"
            f"</tr>"
        )

    table_html = f"""
    <style>

    .access-table-wrap {{
        border: 1px solid #334155;
        border-radius: 14px;
        overflow-x: auto;
        margin: 12px 0 24px;
        background: #151B30;
    }}

    .access-table {{
        width: 100%;
        border-collapse: collapse;
        font-family: sans-serif;
        font-size: 15px;
        color: #F8FAFC;
    }}

    .access-table th {{
        background: #27204B;
        color: #C4B5FD;
        padding: 17px;
        text-align: left;
        white-space: nowrap;
    }}

    .access-table td {{
        background: #18223A;
        color: #F8FAFC;
        padding: 17px;
        border-top: 1px solid #334155;
    }}

    .access-table tr:hover td {{
        background: #253052;
    }}

    </style>

    <div class="access-table-wrap">
        <table class="access-table">
            <thead>
                <tr>
                    <th>User</th>
                    <th>Failed Attempts</th>
                    <th>Login Hour</th>
                    <th>Risk Level</th>
                </tr>
            </thead>
            <tbody>
                {rows_html}
            </tbody>
        </table>
    </div>
    """

    st.html(table_html)

# =====================================
# DARK ALERT FUNCTION
# =====================================

def show_alert(message, risk="High"):

    colors = {
        "High": (
            "#321B30",
            "#A34865",
            "#FECACA"
        ),
        "Medium": (
            "#352B18",
            "#B78B32",
            "#FDE68A"
        ),
        "Low": (
            "#142F2A",
            "#287A60",
            "#A7F3D0"
        )
    }

    bg, border, text = colors.get(
        risk,
        colors["Medium"]
    )

    safe_message = escape(str(message))

    st.html(f"""
    <div style="
        background:{bg};
        border:1px solid {border};
        color:{text};
        padding:20px;
        border-radius:13px;
        margin:15px 0;
        font-family:sans-serif;
        font-weight:600;
    ">
        {safe_message}
    </div>
    """)

# =====================================
# PAGE 1 - DASHBOARD
# =====================================

if page == "Dashboard":

    st.markdown("""
    <div class="access-header">
        <h1>🛡️ ACCESS AI</h1>
        <div class="access-subtitle">
            Intelligent Login Anomaly Detection System
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Security Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Logins", total)
    c2.metric("Low Risk", low)
    c3.metric("Medium Risk", medium)
    c4.metric("High Risk", high)

    st.write("")

    st.subheader("📊 Login Risk Overview")

    risk_counts = (
        df["Risk Level"]
        .value_counts()
        .reindex(
            ["Low", "Medium", "High"],
            fill_value=0
        )
    )

    chart_data = pd.DataFrame({
        "Risk Level": [
            "Low",
            "Medium",
            "High"
        ],
        "Count": [
            int(risk_counts["Low"]),
            int(risk_counts["Medium"]),
            int(risk_counts["High"])
        ]
    })

    chart = (
        alt.Chart(chart_data)
        .mark_bar(
            cornerRadiusTopLeft=8,
            cornerRadiusTopRight=8
        )
        .encode(
            x=alt.X(
                "Risk Level:N",
                sort=["Low", "Medium", "High"],
                title=None,
                axis=alt.Axis(labelAngle=0)
            ),
            y=alt.Y(
                "Count:Q",
                title="Login Attempts",
                axis=alt.Axis(tickMinStep=1)
            ),
            color=alt.Color(
                "Risk Level:N",
                scale=alt.Scale(
                    domain=[
                        "Low",
                        "Medium",
                        "High"
                    ],
                    range=[
                        "#22C55E",
                        "#F59E0B",
                        "#EF4444"
                    ]
                ),
                legend=None
            ),
            tooltip=[
                "Risk Level:N",
                "Count:Q"
            ]
        )
        .properties(
            height=320,
            background="#151B30"
        )
        .configure_view(stroke=None)
        .configure_axis(
            labelColor="#E2E8F0",
            titleColor="#CBD5E1",
            gridColor="#334155",
            domain=False
        )
    )

    st.altair_chart(
        chart,
        width="stretch"
    )

    st.write("")

    st.subheader("📋 Recent Login Activity")

    show_dark_table(df)

    st.subheader("🛡️ Security Status")

    if high > 0:

        show_alert(
            f"🚨 {high} high-risk login attempts require review.",
            "High"
        )

    else:

        show_alert(
            "✅ No high-risk indicators found.",
            "Low"
        )

# =====================================
# PAGE 2 - ANALYZE LOGIN
# =====================================

elif page == "Analyze Login":

    st.title("🔍 Analyze Login")

    st.write(
        "Enter login details to evaluate "
        "the risk level."
    )

    with st.container(border=True):

        username = st.text_input(
            "Username",
            placeholder="Enter username"
        )

        failed_attempts = st.number_input(
            "Failed Login Attempts",
            min_value=0,
            max_value=100,
            value=0
        )

        login_hour = st.slider(
            "Login Hour",
            min_value=0,
            max_value=23,
            value=12
        )

        analyze = st.button(
            "🔍 Analyze Login",
            type="primary"
        )

    if analyze:

        risk = calculate_risk(
            failed_attempts,
            login_hour
        )

        st.subheader("Analysis Result")

        with st.container(border=True):

            st.write(
                "**Username:**",
                username or "Unknown"
            )

            st.write(
                "**Failed Attempts:**",
                failed_attempts
            )

            st.write(
                "**Login Hour:**",
                f"{login_hour:02d}:00"
            )

            st.write(
                "**Risk Level:**",
                risk
            )

            if risk == "High":

                show_alert(
                    "🚨 High-risk login activity detected!",
                    "High"
                )

                st.write(
                    "Reason: Multiple failed attempts "
                    "during unusual hours."
                )

            elif risk == "Medium":

                show_alert(
                    "⚠️ Unusual login activity detected.",
                    "Medium"
                )

                st.write(
                    "Reason: At least one unusual indicator."
                )

            else:

                show_alert(
                    "✅ No suspicious indicators detected.",
                    "Low"
                )

                st.write(
                    "No indicators found under "
                    "the current rules."
                )

# =====================================
# PAGE 3 - LOGIN ACTIVITY
# =====================================

elif page == "Login Activity":

    st.title("📋 Login Activity")

    st.write(
        "Review simulated login records."
    )

    risk_filter = st.selectbox(
        "Filter by Risk Level",
        [
            "All",
            "Low",
            "Medium",
            "High"
        ]
    )

    if risk_filter == "All":

        filtered_df = df

    else:

        filtered_df = df[
            df["Risk Level"] == risk_filter
        ]

    show_dark_table(filtered_df)

    st.metric(
        "Displayed Records",
        len(filtered_df)
    )

    st.caption(
        "All login records are simulated."
    )

# =====================================
# PAGE 4 - SECURITY ALERTS
# =====================================

elif page == "Security Alerts":

    st.title("🚨 Security Alerts")

    st.write(
        "Review unusual login activity."
    )

    alerts = df[
        df["Risk Level"].isin(
            ["High", "Medium"]
        )
    ]

    if alerts.empty:

        show_alert(
            "✅ No suspicious indicators found.",
            "Low"
        )

    else:

        show_alert(
            f"⚠️ {len(alerts)} login attempts require review.",
            "Medium"
        )

        for _, row in alerts.iterrows():

            with st.container(border=True):

                st.subheader(
                    f"👤 {row['User']}"
                )

                st.write(
                    "**Failed Attempts:**",
                    row["Failed Attempts"]
                )

                st.write(
                    "**Login Hour:**",
                    f"{row['Login Hour']:02d}:00"
                )

                st.write(
                    "**Risk Level:**",
                    row["Risk Level"]
                )

                if row["Risk Level"] == "High":

                    show_alert(
                        "🚨 High Risk - Immediate Review",
                        "High"
                    )

                else:

                    show_alert(
                        "⚠️ Medium Risk - Review Required",
                        "Medium"
                    )

# =====================================
# FOOTER
# =====================================

st.write("")

st.caption(
    "© ACCESS AI | Cybersecurity Educational Project"
)

st.caption(
    "Educational prototype using simulated data "
    "and rule-based detection. Not an AI model yet."
)
