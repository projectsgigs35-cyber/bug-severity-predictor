import plotly.express as px
import streamlit as st


# ---------------- HEATMAP ----------------
def correlation_heatmap(df):
    try:
        fig = px.imshow(
            df.corr(numeric_only=True),
            text_auto=True,
            color_continuous_scale="RdBu_r"
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Error creating heatmap: {e}")


# ---------------- FEATURE DISTRIBUTION ----------------
def feature_distribution(df, feature):
    try:
        if 'defect' in df.columns:
            fig = px.histogram(
                df,
                x=feature,
                color="defect",
                barmode="overlay",
                opacity=0.7
            )
        else:
            fig = px.histogram(
                df,
                x=feature,
                barmode="overlay",
                opacity=0.7
            )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Error creating distribution chart: {e}")


# ---------------- CODE CHURN VS DEFECT ----------------
def churn_vs_defect(df):
    try:
        fig = px.scatter(
            df,
            x="code_churn",
            y="defect",
            color="defect",
            opacity=0.7
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Error creating scatter plot: {e}")


# ---------------- EXPERIENCE VS DEFECT ----------------
def experience_vs_defect(df):
    try:
        fig = px.box(
            df,
            x="defect",
            y="developer_experience_years",
            color="defect"
        )
        st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error(f"Error creating box plot: {e}")