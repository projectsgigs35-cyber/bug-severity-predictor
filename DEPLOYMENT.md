# 🚀 Deployment Guide for Bug Severity Predictor

## Option 1: Streamlit Cloud (Recommended)

### Step 1: Prepare Your Repository
1. Create a GitHub repository for your project
2. Upload all files from your project directory:
   - `app.py` (main application)
   - `requirements.txt`
   - `packages.txt`
   - `.streamlit/config.toml`
   - `README.md`
   - `components/` folder
   - `data/` folder (with your dataset)
   - `models/` folder (with trained models)

### Step 2: Deploy on Streamlit Cloud
1. Go to [https://share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository
5. Set the main file path to: `app.py`
6. Click "Deploy"

### Step 3: Access Your App
- Your app will be available at: `https://your-username-your-repo-name.streamlit.app`
- Share this URL with others!

## Option 2: Local Deployment

### Using Docker
```bash
# Create Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
```

```bash
# Build and run
docker build -t bug-predictor .
docker run -p 8501:8501 bug-predictor
```

### Using Heroku
1. Create `Procfile`:
   ```
   web: streamlit run app.py --server.port $PORT --server.headless true
   ```

2. Deploy using Heroku CLI:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

## Option 3: Cloud Platforms

### AWS EC2
```bash
# Install dependencies
sudo apt update
sudo apt install python3-pip
pip install -r requirements.txt

# Run the app
streamlit run app.py --server.port 80 --server.address 0.0.0.0
```

### Google Cloud Run
```yaml
# cloudbuild.yaml
steps:
- name: 'gcr.io/cloud-builders/docker'
  args: ['build', '-t', 'gcr.io/$PROJECT_ID/bug-predictor', '.']
- name: 'gcr.io/cloud-builders/docker'
  args: ['push', 'gcr.io/$PROJECT_ID/bug-predictor']
- name: 'gcr.io/google.com/cloudsdktool/cloud-sdk'
  entrypoint: gcloud
  args:
  - 'run'
  - 'deploy'
  - 'bug-predictor'
  - '--image'
  - 'gcr.io/$PROJECT_ID/bug-predictor'
  - '--platform'
  - 'managed'
  - '--port'
  - '8501'
```

## Features Included

✅ **Manual Feature Input**: Real feature names with descriptions and ranges
✅ **Dark/Light Mode**: Theme toggle in sidebar
✅ **Interactive Visualizations**: Charts and correlation heatmaps
✅ **Multiple ML Models**: Random Forest, SVM, Logistic Regression, XGBoost
✅ **Dataset Upload**: CSV file upload with validation
✅ **Responsive Design**: Works on desktop and mobile
✅ **Error Handling**: Robust error handling for file uploads and predictions

## Troubleshooting

### Common Issues:

1. **Model Loading Errors**: Ensure model files are in the `models/` directory
2. **Memory Issues**: For large datasets, consider using `@st.cache_data`
3. **Port Conflicts**: Change port in `.streamlit/config.toml`
4. **File Upload Limits**: Increase limits in Streamlit config

### Performance Optimization:

- Use `@st.cache_data` for expensive operations
- Implement pagination for large datasets
- Use background processing for heavy computations
- Optimize model loading with `@st.cache_resource`

## Security Considerations

- Never commit sensitive data or API keys
- Use environment variables for secrets
- Implement proper authentication if needed
- Validate all user inputs
- Use HTTPS in production

## Support

For deployment issues, check:
- [Streamlit Documentation](https://docs.streamlit.io)
- [Streamlit Community Forum](https://discuss.streamlit.io)
- [GitHub Issues](https://github.com/streamlit/streamlit/issues)

---

🎉 **Your Bug Severity Predictor is ready for deployment!**