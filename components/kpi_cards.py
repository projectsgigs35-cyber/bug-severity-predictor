import streamlit as st

def show_kpis(df):
    total = len(df)
    defects = df["defect"].sum()
    safe = total - defects
    risk_percent = (defects / total) * 100 if total > 0 else 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="card">
        <h4>📦 Total Modules</h4>
        <h2>{total}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card">
        <h4>🐞 Defective</h4>
        <h2>{defects}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="card">
        <h4>✅ Safe</h4>
        <h2>{safe}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="card">
        <h4>⚠️ High Risk %</h4>
        <h2>{risk_percent:.2f}%</h2>
        </div>
        """, unsafe_allow_html=True)