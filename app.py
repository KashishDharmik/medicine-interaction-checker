import streamlit as st
import pandas as pd

# Load the CSV file
df = pd.read_csv("drug_interactions.csv")

st.title("Medicine Interaction Checker")

df = pd.read_csv("drug_interactions.csv")
medicines = sorted(
    list(
        set(df["Drug1"]).union(set(df["Drug2"]))
    )
)
drug1 = st.selectbox("Select first medicine", medicines)

drug2 = st.selectbox("Select second medicine", medicines)

if st.button("Check Interaction"):

    drug1 = drug1.strip().lower()
    drug2 = drug2.strip().lower()

    result = df[
        (
            (df["Drug1"].str.lower() == drug1) &
            (df["Drug2"].str.lower() == drug2)
        )
        |
        (
            (df["Drug1"].str.lower() == drug2) &
            (df["Drug2"].str.lower() == drug1)
        )
    ]

    if len(result) > 0:

        st.success("Interaction Found!")

        severity = result.iloc[0]["Severity"]

        if severity == "High":
            st.error(f"Severity: {severity}")

        elif severity == "Medium":
            st.warning(f"Severity: {severity}")

        else:
            st.success(f"Severity: {severity}")

        st.info(result.iloc[0]["Description"])

    else:
        st.warning("No interaction found.")