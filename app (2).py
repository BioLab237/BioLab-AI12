
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="BioLab AI",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 BioLab AI")
st.caption("Biomedical Laboratory & Research Intelligence")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Laboratory Intelligence",
        "Scientific Research",
        "Biomedical Analytics",
        "Molecular Research"
    ]
)

data = {
    "Test": [
        "Haematology", "Biochemistry", "Microbiology",
        "Haematology", "Biochemistry", "Serology",
        "Haematology", "Biochemistry", "Microbiology",
        "Serology"
    ],
    "TAT": [35, 48, 90, 42, 55, 60, 38, 50, 105, 65],
    "QC": [
        "Pass", "Pass", "Pass", "Pass", "Review",
        "Pass", "Pass", "Pass", "Review", "Pass"
    ]
}

df = pd.DataFrame(data)

if menu == "Dashboard":
    st.header("Platform Overview")
    st.write("Welcome to BioLab AI.")

    c1, c2, c3 = st.columns(3)

    c1.metric("Laboratory Records", len(df))
    c2.metric("Average TAT", f"{df['TAT'].mean():.1f} min")
    c3.metric(
        "QC Pass Rate",
        f"{(df['QC'].eq('Pass').mean()*100):.1f}%"
    )

    st.subheader("Laboratory Performance")
    st.dataframe(df, use_container_width=True)

elif menu == "Laboratory Intelligence":
    st.header("Laboratory Intelligence")

    summary = df.groupby("Test")["TAT"].mean().reset_index()

    fig = px.bar(
        summary,
        x="Test",
        y="TAT",
        title="Average Turnaround Time"
    )

    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df, use_container_width=True)

elif menu == "Scientific Research":
    st.header("Scientific Research")
    st.write("Research literature and scientific investigation.")

elif menu == "Biomedical Analytics":
    st.header("Biomedical Analytics")
    st.write("Biomedical data analysis workspace.")

elif menu == "Molecular Research":
    st.header("Molecular Research")
    st.write("Molecular biology and bioinformatics workspace.")

st.divider()
st.caption("BioLab AI | Development Version 0.1")
