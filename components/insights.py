import streamlit as st
import pandas as pd

def show_insights(df):

    st.subheader("📊 Risk Drivers Analysis")

    st.write("### Top Correlated Features with Defects")

    corr = df.corr(numeric_only=True)["defect"].sort_values(ascending=False)

    st.bar_chart(corr)
    
    st.write("### Key Observations")

    st.info("High code churn increases defect probability")
    st.info("Low test coverage strongly correlates with bugs")
    st.info("High complexity modules are more defect-prone")