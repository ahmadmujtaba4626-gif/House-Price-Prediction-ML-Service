# House Price Prediction ML Service

This project is a starter template for a house price prediction API service in Python.

The service is built with FastAPI and exposes a `/predict` endpoint that currently uses a simple placeholder formula. You can later replace this with a trained machine learning model (for example, a scikit-learn regression model saved to disk).

## Setup

1. **Open a terminal** in the `House-Price-Prediction-ML-Service` folder.

2. **Create a virtual environment** (recommended):

   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server**:

   ```bash
   uvicorn app:app --reload
   ```

5. **Test the service**:

   - Open your browser at `http://127.0.0.1:8000` to see the health message.
   - Open the interactive docs at `http://127.0.0.1:8000/docs` to try the `/predict` endpoint.

## Connecting to GitHub

This folder matches your GitHub repository `House-Price-Prediction-ML-Service`.

After you install Git for Windows, you can run:

```bash
git init
git remote add origin https://github.com/ahmadmujtaba4626-gif/House-Price-Prediction-ML-Service.git
git add .
git commit -m "Initial project scaffold"
git branch -M main
git push -u origin main
```

This will push the local project to your GitHub repository.
