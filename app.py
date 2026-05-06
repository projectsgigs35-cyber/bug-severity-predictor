import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

# Add components to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'components'))

from sidebar import render_sidebar
from charts import correlation_heatmap, feature_distribution, churn_vs_defect, experience_vs_defect
from insights import show_insights
from kpi_cards import show_kpis
from simulation import simulation_inputs

# Feature descriptions and ranges
FEATURE_INFO = {
    'lines_of_code': {'desc': 'Total lines of code in the module', 'min': 0, 'max': 10000, 'default': 100, 'step': 1},
    'cyclomatic_complexity': {'desc': 'Cyclomatic complexity measure', 'min': 1, 'max': 50, 'default': 5, 'step': 0.1},
    'num_functions': {'desc': 'Number of functions in the module', 'min': 0, 'max': 100, 'default': 5, 'step': 1},
    'num_classes': {'desc': 'Number of classes in the module', 'min': 0, 'max': 50, 'default': 2, 'step': 1},
    'comment_density': {'desc': 'Percentage of comments in code (0-100%)', 'min': 0.0, 'max': 100.0, 'default': 20.0, 'step': 0.1},
    'code_churn': {'desc': 'Code changes frequency', 'min': 0, 'max': 1000, 'default': 10, 'step': 1},
    'developer_experience_years': {'desc': 'Years of developer experience', 'min': 0, 'max': 30, 'default': 3, 'step': 0.5},
    'num_developers': {'desc': 'Number of developers working on module', 'min': 1, 'max': 20, 'default': 3, 'step': 1},
    'commit_frequency': {'desc': 'Average commits per day', 'min': 0, 'max': 50, 'default': 5, 'step': 0.1},
    'bug_fix_commits': {'desc': 'Number of bug fix commits', 'min': 0, 'max': 100, 'default': 2, 'step': 1},
    'past_defects': {'desc': 'Number of past defects found', 'min': 0, 'max': 50, 'default': 1, 'step': 1},
    'test_coverage': {'desc': 'Test coverage percentage (0-100%)', 'min': 0.0, 'max': 100.0, 'default': 70.0, 'step': 0.1},
    'duplication_percentage': {'desc': 'Code duplication percentage (0-100%)', 'min': 0.0, 'max': 100.0, 'default': 5.0, 'step': 0.1},
    'avg_function_length': {'desc': 'Average function length (lines)', 'min': 1, 'max': 200, 'default': 15, 'step': 1},
    'depth_of_inheritance': {'desc': 'Inheritance depth in class hierarchy', 'min': 0, 'max': 10, 'default': 2, 'step': 1},
    'response_for_class': {'desc': 'Response for class metric', 'min': 0, 'max': 100, 'default': 10, 'step': 1},
    'coupling_between_objects': {'desc': 'Coupling between objects metric', 'min': 0, 'max': 100, 'default': 5, 'step': 1},
    'lack_of_cohesion': {'desc': 'Lack of cohesion metric', 'min': 0, 'max': 100, 'default': 20, 'step': 1},
    'build_failures': {'desc': 'Number of build failures', 'min': 0, 'max': 50, 'default': 0, 'step': 1},
    'static_analysis_warnings': {'desc': 'Number of static analysis warnings', 'min': 0, 'max': 100, 'default': 5, 'step': 1},
    'security_vulnerabilities': {'desc': 'Number of security vulnerabilities', 'min': 0, 'max': 20, 'default': 0, 'step': 1},
    'performance_issues': {'desc': 'Number of performance issues', 'min': 0, 'max': 20, 'default': 0, 'step': 1}
}

# Theme configuration
def set_theme():
    # Apply theme based on session state
    if st.session_state.get('theme', 'light') == 'dark':
        st.markdown("""
        <style>
        .stApp {
            background-color: #0e1117;
            color: #fafafa;
        }
        .stSidebar {
            background-color: #262730;
        }
        .stTextInput, .stNumberInput, .stSelectbox, .stSlider {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stTextInput input, .stNumberInput input {
            background-color: #262730 !important;
            color: #fafafa !important;
            border-color: #4a4a4a !important;
        }
        .stSelectbox select {
            background-color: #262730 !important;
            color: #fafafa !important;
            border-color: #4a4a4a !important;
        }
        </style>
        """, unsafe_allow_html=True)

st.set_page_config(page_title="Bug Severity Predictor", layout="wide")

# Apply theme
set_theme()

# Load models
@st.cache_resource
def load_models():
    models = {}
    model_dir = os.path.join(os.path.dirname(__file__), 'models')
    
    try:
        models['Random Forest'] = joblib.load(os.path.join(model_dir, 'random_forest_model.joblib'))
    except Exception as e:
        st.warning(f"Could not load Random Forest model: {e}")
    
    try:
        models['SVM'] = joblib.load(os.path.join(model_dir, 'svm_model.joblib'))
    except Exception as e:
        st.warning(f"Could not load SVM model: {e}")
    
    try:
        models['Logistic Regression'] = joblib.load(os.path.join(model_dir, 'logistic_regression_model.joblib'))
    except Exception as e:
        st.warning(f"Could not load Logistic Regression model: {e}")
    
    try:
        models['XGBoost'] = joblib.load(os.path.join(model_dir, 'xgboost_model.joblib'))
    except Exception as e:
        st.warning(f"Could not load XGBoost model: {e}")
    
    return models

@st.cache_data
def load_dataset(file):
    try:
        if file is None:
            return None
        # Reset file pointer to beginning
        file.seek(0)
        df = pd.read_csv(file)
        if df.empty:
            st.error("❌ The uploaded file is empty. Please upload a valid CSV file.")
            return None
        if len(df.columns) == 0:
            st.error("❌ No columns found in the CSV file. Please check the file format.")
            return None
        return df
    except pd.errors.EmptyDataError:
        st.error("❌ The CSV file appears to be empty or corrupted. Please upload a valid file.")
        return None
    except Exception as e:
        st.error(f"❌ Error reading CSV file: {str(e)}")
        return None

models = load_models()

# Sidebar Navigation
menu, uploaded_file = render_sidebar()
page = menu

# ================= OVERVIEW PAGE =================
if page == "Overview":
    st.title("🐞 Bug Severity Predictor")
    st.markdown("---")
    
    if uploaded_file:
        df = load_dataset(uploaded_file)
        
        if df is not None:
            st.subheader("Dataset Overview")
            st.write(f"Dataset shape: {df.shape}")
            st.write(f"Columns: {', '.join(df.columns.tolist())}")
            
            # Show KPIs if 'defect' column exists
            if 'defect' in df.columns:
                show_kpis(df)
            
            st.subheader("First 10 rows")
            st.dataframe(df.head(10), use_container_width=True)
    else:
        st.info("👈 Upload a dataset from the sidebar to get started!")
        st.markdown("""
        ### How to use this application:
        1. **Upload Dataset** - Upload your CSV file from the sidebar
        2. **Visual Analysis** - Explore data with interactive charts
        3. **Prediction** - Predict defects for individual samples
        4. **Dataset** - Full dataset exploration and analysis
        5. **Model Insights** - View model performance and insights
        """)

# ================= VISUAL ANALYSIS PAGE =================
elif page == "Visual Analysis":
    st.title("📊 Visual Analysis")
    
    if uploaded_file:
        df = load_dataset(uploaded_file)
        
        if df is not None:
            analysis_type = st.selectbox(
                "Select Analysis Type",
                ["Correlation Heatmap", "Feature Distribution", "Code Churn vs Defect", "Experience vs Defect"]
            )
            
            if analysis_type == "Correlation Heatmap":
                st.subheader("Correlation Heatmap")
                correlation_heatmap(df)
            
            elif analysis_type == "Feature Distribution":
                feature = st.selectbox("Select Feature", df.columns)
                st.subheader(f"Distribution of {feature}")
                feature_distribution(df, feature)
            
            elif analysis_type == "Code Churn vs Defect":
                st.subheader("Code Churn vs Defect Analysis")
                if "code_churn" in df.columns and "defect" in df.columns:
                    churn_vs_defect(df)
                else:
                    st.warning("Dataset must contain 'code_churn' and 'defect' columns")
            
            elif analysis_type == "Experience vs Defect":
                st.subheader("Developer Experience vs Defect")
                if "developer_experience_years" in df.columns and "defect" in df.columns:
                    experience_vs_defect(df)
                else:
                    st.warning("Dataset must contain 'developer_experience_years' and 'defect' columns")
    else:
        st.info("👈 Upload a dataset from the sidebar to view analysis")

# ================= PREDICTION PAGE =================
elif page == "Prediction":
    st.title("🎯 Single Prediction")
    
    if len(models) == 0:
        st.error("❌ No models available. Please check the models directory.")
    else:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            model_name = st.selectbox("Select Model", list(models.keys()))
            model = models[model_name]
        
        with col2:
            input_method = st.radio("Input Method", ["Manual", "Upload CSV"])
        
        st.markdown("---")
        
        if input_method == "Upload CSV":
            uploaded_csv = st.file_uploader("Upload sample row CSV", type=['csv'])
            
            if uploaded_csv:
                df = pd.read_csv(uploaded_csv)
                input_data = df.iloc[0].values.reshape(1, -1)
                
                if st.button("Predict"):
                    try:
                        pred = model.predict(input_data)
                        prob = model.predict_proba(input_data) if hasattr(model, 'predict_proba') else None
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if pred[0] == 1:
                                st.error("🐞 Prediction: Defective")
                            else:
                                st.success("✅ Prediction: Non-Defective")
                        
                        if prob is not None:
                            with col2:
                                st.metric("Confidence", f"{max(prob[0]) * 100:.2f}%")
                    except Exception as e:
                        st.error(f"Prediction error: {e}")
        
        else:  # Manual input
            st.subheader("📝 Enter Feature Values")

            if not uploaded_file:
                st.warning("⚠️ Please upload a dataset first to see available features")
                st.info("Upload a CSV file from the sidebar to enable manual feature input with proper feature names and ranges.")
            else:
                df = load_dataset(uploaded_file)
                
                if df is None:
                    st.error("❌ Unable to load dataset. Please check the file and try again.")
                else:
                    available_features = [col for col in df.columns if col != 'defect']
                    
                    st.markdown("**Select features to include in prediction:**")
                    st.markdown("💡 **Note:** The model was trained on all 22 features. For best results, include all features.")
                    
                    # Quick select options
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("✅ Select All Features", use_container_width=True):
                            st.session_state.selected_features = available_features
                            st.rerun()
                    with col2:
                        if st.button("❌ Clear Selection", use_container_width=True):
                            st.session_state.selected_features = []
                            st.rerun()
                    
                    selected_features = st.multiselect(
                        "Choose features",
                        available_features,
                        default=st.session_state.get('selected_features', available_features),  # Default to ALL features
                        help="Select the features you want to use for prediction. The model expects all 22 features for optimal performance."
                    )
                    
                    # Store selection in session state
                    st.session_state.selected_features = selected_features
                    
                    # Check if all features are selected
                    if len(selected_features) != len(available_features):
                        st.warning(f"⚠️ You selected {len(selected_features)} out of {len(available_features)} features. The model was trained on all {len(available_features)} features. Consider selecting all features for better predictions.")
                        
                        # Show missing features
                        missing_features = [f for f in available_features if f not in selected_features]
                        if missing_features:
                            with st.expander("📋 Missing Features"):
                                st.write("The following features are not selected:")
                                for feature in missing_features:
                                    st.write(f"• {feature.replace('_', ' ').title()}")
                    else:
                        st.success("✅ All features selected - optimal for model performance!")
                    
                    if selected_features:
                        st.markdown("---")
                        st.markdown("**Enter values for selected features:**")
                        
                        cols = st.columns(2)
                        inputs = {}
                        
                        for i, feature in enumerate(selected_features):
                            with cols[i % 2]:
                                if feature in FEATURE_INFO:
                                    info = FEATURE_INFO[feature]
                                    st.markdown(f"**{feature.replace('_', ' ').title()}**")
                                    st.caption(info['desc'])
                                    
                                    # Determine input type based on feature
                                    if 'percentage' in feature or 'coverage' in feature or 'density' in feature:
                                        inputs[feature] = st.slider(
                                            f"{feature} (%)",
                                            min_value=float(info['min']),
                                            max_value=float(info['max']),
                                            value=float(info['default']),
                                            step=float(info['step']),
                                            key=f"slider_{feature}"
                                        )
                                    elif 'experience' in feature:
                                        inputs[feature] = st.slider(
                                            f"{feature} (years)",
                                            min_value=float(info['min']),
                                            max_value=float(info['max']),
                                            value=float(info['default']),
                                            step=float(info['step']),
                                            key=f"slider_{feature}"
                                        )
                                    else:
                                        inputs[feature] = st.number_input(
                                            f"{feature}",
                                            min_value=float(info['min']),
                                            max_value=float(info['max']),
                                            value=float(info['default']),
                                            step=float(info['step']),
                                            key=f"input_{feature}"
                                        )
                                else:
                                    # Fallback for unknown features
                                    st.markdown(f"**{feature.replace('_', ' ').title()}**")
                                    inputs[feature] = st.number_input(
                                        f"{feature}",
                                        value=0.0,
                                        step=0.1,
                                        key=f"input_{feature}"
                                    )
                        
                        st.markdown("---")
                        
                        if st.button("🔮 Predict Defect", use_container_width=True, type="primary"):
                            # Validate that all required features are selected
                            if len(selected_features) != 22:
                                st.error(f"❌ Model requires exactly 22 features, but you selected {len(selected_features)}. Please select all features for accurate predictions.")
                                st.info("💡 Use the 'Select All Features' button above to include all required features.")
                            else:
                                try:
                                    # Prepare input data in correct order (matching training order)
                                    input_data = np.array([inputs[feature] for feature in selected_features]).reshape(1, -1)
                                    
                                    pred = model.predict(input_data)
                                    prob = model.predict_proba(input_data) if hasattr(model, 'predict_proba') else None
                                    
                                    st.markdown("---")
                                    col1, col2 = st.columns(2)
                                    
                                    with col1:
                                        if pred[0] == 1:
                                            st.error("🐞 **Prediction: Defective Module**")
                                            st.markdown("⚠️ This module is predicted to have defects")
                                        else:
                                            st.success("✅ **Prediction: Non-Defective Module**")
                                            st.markdown("🎉 This module appears to be defect-free")
                                    
                                    if prob is not None:
                                        with col2:
                                            confidence = max(prob[0]) * 100
                                            st.metric("Confidence", f"{confidence:.1f}%")
                                            
                                            # Add confidence indicator
                                            if confidence > 80:
                                                st.success("High confidence prediction")
                                            elif confidence > 60:
                                                st.warning("Medium confidence prediction")
                                            else:
                                                st.error("Low confidence prediction")
                                
                                except Exception as e:
                                    st.error(f"❌ Prediction error: {str(e)}")
                                    st.info("💡 Make sure all feature values are within reasonable ranges and the model is properly loaded.")
                    else:
                        st.info("👆 Select at least one feature to proceed with prediction")

# ================= DATASET PAGE =================
elif page == "Dataset":
    st.title("📁 Dataset Exploration")
    
    if uploaded_file:
        df = load_dataset(uploaded_file)
        
        if df is not None:
            tab1, tab2, tab3, tab4 = st.tabs(["Data", "Summary", "Missing Values", "Correlations"])
            
            with tab1:
                st.subheader("Dataset Preview")
                st.dataframe(df, use_container_width=True)
            
            with tab2:
                st.subheader("Statistical Summary")
                st.dataframe(df.describe(), use_container_width=True)
            
            with tab3:
                st.subheader("Missing Values")
                missing = df.isnull().sum()
                if missing.sum() == 0:
                    st.success("✅ No missing values!")
                else:
                    st.dataframe(missing[missing > 0])
            
            with tab4:
                st.subheader("Correlation Matrix")
                fig, ax = plt.subplots(figsize=(10, 8))
                sns.heatmap(df.corr(numeric_only=True), annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
                st.pyplot(fig)
    else:
        st.info("👈 Upload a dataset from the sidebar to explore it")

# ================= MODEL INSIGHTS PAGE =================
elif page == "Model Insights":
    st.title("🧠 Model Insights")
    
    if uploaded_file:
        df = load_dataset(uploaded_file)
        
        if df is not None:
            if 'defect' in df.columns:
                show_insights(df)
                
                st.markdown("---")
                st.subheader("Model Comparison")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Available Models", len(models))
                with col2:
                    st.metric("Total Records", len(df))
            else:
                st.warning("⚠️ Dataset must contain a 'defect' column for insights")
    else:
        st.info("👈 Upload a dataset to see model insights")

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Dataset Info")
if uploaded_file:
    df = load_dataset(uploaded_file)
    if df is not None:
        st.sidebar.metric("Records", len(df))
        st.sidebar.metric("Features", len(df.columns))

st.sidebar.markdown("---")
st.sidebar.info("🚀 AI Bug Severity Predictor v1.0")
