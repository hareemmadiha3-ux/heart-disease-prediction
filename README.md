# Heart Disease Prediction System

## Description
This is a machine learning project that predicts whether a person has heart disease based on medical input data. The system uses a trained model to analyze health parameters and provide risk assessment through a user-friendly web interface.

## Tech Stack
- **Python** - Core programming language
- **Flask** - Web framework for the application
- **Scikit-learn** - Machine learning library for model training and prediction
- **Pandas** - Data manipulation and analysis
- **HTML/CSS** - Frontend interface

## Features
- **User Input Form**: Web-based form for entering health data
- **Risk Prediction**: Machine learning model predicts heart disease risk
- **Result Display**: Clear presentation of prediction results on the UI
- **Model Metrics**: Display of model accuracy and evaluation metrics
- **Responsive Design**: Clean and intuitive user interface

## Project Structure
```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── src/                   # Core functionality
│   ├── evaluate.py        # Model evaluation scripts
│   ├── predict.py         # Prediction logic
│   └── train.py           # Model training scripts
├── data/                  # Dataset directory
│   └── raw/
│       └── heart.csv      # Raw heart disease dataset
├── models/                # Model directory
│   └── train_model.py     # Model training script
├── notebooks/             # Jupyter notebooks
│   └── eda.ipynb          # Exploratory data analysis
├── reports/               # Generated reports
├── src/                   # Source code (additional scripts)
├── static/                # Static files
│   └── style.css          # CSS stylesheets
├── templates/             # HTML templates
│   ├── index.html         # Main page template
│   └── result.html        # Results page template
└── utils/                 # Utility functions
```

## Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/heart-disease-prediction.git
   cd heart-disease-prediction
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure the dataset is in place**
   - The heart disease dataset should be located at `data/raw/heart.csv`

## How to Run

1. **Train the model** (if not already trained)
   ```bash
   python src/train.py
   ```

2. **Start the Flask application**
   ```bash
   python app.py
   ```

3. **Open your browser**
   - Navigate to `http://localhost:5000` (or the port specified in the console)

4. **Use the application**
   - Fill in the health data form
   - Click "Predict" to get the heart disease risk assessment

## Example Output

![Prediction Result Screenshot](path/to/screenshot.png)
*Example of the prediction result page showing risk assessment and model metrics*

## Author

[Your Name]  
[Your Email]  
[Your GitHub Profile]

---

*This project is for educational purposes. Always consult with healthcare professionals for medical advice.*