# Bug Severity Predictor

An AI-powered web application for predicting software defects using machine learning models. Built with Streamlit, this app provides comprehensive analysis and prediction capabilities for software quality assessment.

## Features

- 🐞 **Defect Prediction**: Predict software defects using multiple ML models (Random Forest, SVM, Logistic Regression, XGBoost)
- 📊 **Visual Analysis**: Interactive charts and correlation heatmaps
- 📈 **Dataset Exploration**: Full dataset analysis with statistics and insights
- 🎯 **Manual Input**: User-friendly feature input with descriptions and ranges
- 🌙 **Dark/Light Mode**: Toggle between themes for better user experience
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Dataset Features

The app analyzes 22 software metrics including:
- Lines of code and cyclomatic complexity
- Code churn and developer experience
- Test coverage and duplication percentage
- Build failures and security vulnerabilities
- And many more quality metrics

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd bug-severity-predictor
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

## Deployment

### Streamlit Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set the main file path to `app.py`
5. Click Deploy!

### Local Deployment

The app runs on `http://localhost:8501` by default.

## Usage

1. **Upload Dataset**: Upload your CSV file containing software metrics
2. **Explore Data**: View statistics, correlations, and visualizations
3. **Make Predictions**:
   - Manual input: Select features and enter values with guidance
   - CSV upload: Upload a sample row for prediction
4. **Analyze Results**: View predictions with confidence scores

## Models

The app includes pre-trained models:
- Random Forest Classifier
- Support Vector Machine (SVM)
- Logistic Regression
- XGBoost Classifier

All models are trained on normalized software defect datasets.

## Technologies Used

- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Matplotlib, Seaborn
- **Machine Learning**: Scikit-learn, XGBoost
- **Model Persistence**: Joblib

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please open an issue on GitHub or contact the development team.