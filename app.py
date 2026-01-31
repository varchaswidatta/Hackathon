import streamlit as st
import pandas as pd
import random

# -----------------------------
# Hackathon Prototype Dashboard
# Workforce Presence Intelligence System
# -----------------------------

st.set_page_config(page_title="Workforce Presence Intelligence", layout="wide")

st.title("🏢 Workforce Presence Intelligence System")
st.markdown("Prototype built for Scenario-based Workforce Presence Hackathon")

# Sample Employee Dataset
data = {
    "Employee": ["Amit", "Sara", "John", "Meena", "David"],
    "Role": ["Developer", "Manager", "Support", "Engineer", "HR"],
    "Commute_Burden": [8, 3, 5, 7, 2],
    "Engagement_Level": [7, 8, 5, 4, 9],
    "Region": ["India", "US", "Europe", "India", "US"],
}

df = pd.DataFrame(data)

# Sidebar Navigation
st.sidebar.title("📌 Scenarios")
scenario = st.sidebar.radio(
    "Select Scenario Module",
    ["Scenario 1: Fairness", "Scenario 2: Impact Over Time",
     "Scenario 3: Trust Risk", "Scenario 4: Global Adaptation"]
)

# -----------------------------
# Scenario 1: Fairness Module
# -----------------------------
if scenario == "Scenario 1: Fairness":
    st.header("✅ Scenario 1 – Policy Perception & Fairness")

    st.write("Evaluating whether presence requirements feel justified across roles.")

    df["Fairness_Score"] = 10 - df["Commute_Burden"]

    st.subheader("Fairness Scores by Employee")
    st.dataframe(df[["Employee", "Role", "Commute_Burden", "Fairness_Score"]])

    st.success("Verdict: Fairness depends on role necessity + personal constraints, not uniform rules.")

# -----------------------------
# Scenario 2: Collaboration Impact Module
# -----------------------------
elif scenario == "Scenario 2: Impact Over Time":
    st.header("📈 Scenario 2 – Collaboration & Productivity Impact")

    st.write("Tracking meaningful collaboration outcomes over time instead of attendance spikes.")

    weeks = ["Week 1", "Week 2", "Week 3", "Week 4"]
    productivity = [random.randint(60, 80), random.randint(65, 85),
                    random.randint(70, 90), random.randint(75, 95)]

    impact_df = pd.DataFrame({"Week": weeks, "Productivity Score": productivity})

    st.line_chart(impact_df.set_index("Week"))

    st.info("Verdict: Real impact is measured through sustained productivity and collaboration trends.")

# -----------------------------
# Scenario 3: Trust Risk Module
# -----------------------------
elif scenario == "Scenario 3: Trust Risk":
    st.header("⚠️ Scenario 3 – Trust Erosion & Disengagement Detection")

    st.write("Detecting early disengagement even when employees meet attendance requirements.")

    df["Trust_Risk"] = df["Engagement_Level"].apply(lambda x: "High" if x < 6 else "Low")

    st.subheader("Disengagement Risk Alerts")
    st.dataframe(df[["Employee", "Engagement_Level", "Trust_Risk"]])

    st.warning("Employees with low engagement may quietly disengage or exit without complaints.")

# -----------------------------
# Scenario 4: Global Adaptation Module
# -----------------------------
elif scenario == "Scenario 4: Global Adaptation":
    st.header("🌍 Scenario 4 – Regional Adaptation Strategy")

    st.write("Adapting presence expectations across regions while maintaining cohesion.")

    region_policy = {
        "India": "Hybrid: 3 office days/week",
        "US": "Hybrid: 2 office days/week",
        "Europe": "Flexible: Role-based presence",
    }

    df["Recommended Policy"] = df["Region"].map(region_policy)

    st.subheader("Region-Specific Presence Recommendations")
    st.dataframe(df[["Employee", "Region", "Recommended Policy"]])

    st.success("Verdict: Policies should adapt locally while following shared organizational principles.")

# Footer
st.markdown("---")
st.caption("Hackathon Prototype: Workforce Presence Strategy Dashboard")