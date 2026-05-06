import streamlit as st

def render_sidebar():
    st.sidebar.markdown("## ⚙️ AI Bug Predictor")

    # Theme toggle
    if 'theme' not in st.session_state:
        st.session_state.theme = 'light'

    theme_icon = "🌙" if st.session_state.theme == 'light' else "🌞"
    if st.sidebar.button(f'{theme_icon} Toggle Theme'):
        st.session_state.theme = 'dark' if st.session_state.theme == 'light' else 'light'
        st.rerun()

    st.sidebar.markdown("---")

    menu = st.sidebar.radio(
        "Navigation",
        ["Overview", "Visual Analysis", "Prediction", "Dataset", "Model Insights"]
    )

    uploaded_file = st.sidebar.file_uploader(
        "📁 Upload Dataset",
        type=["csv"]
    )

    st.sidebar.markdown("---")
    st.sidebar.info("🚀 Intelligent Software Quality Analytics")

    return menu, uploaded_file