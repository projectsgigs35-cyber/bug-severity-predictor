import streamlit as st

def simulation_inputs(features):
    st.subheader("🎮 What-if Simulation")

    inputs = []

    col1, col2 = st.columns(2)

    for i, feature in enumerate(features):

        with col1 if i % 2 == 0 else col2:

            if "percentage" in feature or "coverage" in feature:
                val = st.slider(feature, 0, 100, 50)

            elif "experience" in feature:
                val = st.slider(feature, 0, 20, 5)

            else:
                val = st.number_input(feature, value=0.0)

            inputs.append(val)

    return inputs