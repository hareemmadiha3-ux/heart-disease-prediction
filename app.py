from flask import Flask, render_template, request
from src.predict import predict_risk

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Collect ALL 13 inputs
        input_data = [
            float(request.form['age']),
            float(request.form['sex']),
            float(request.form['cp']),
            float(request.form['trestbps']),
            float(request.form['chol']),
            float(request.form['fbs']),
            float(request.form['restecg']),
            float(request.form['thalach']),
            float(request.form['exang']),
            float(request.form['oldpeak']),
            float(request.form['slope']),
            float(request.form['ca']),
            float(request.form['thal'])
        ]

        # Get prediction
        risk, level = predict_risk(input_data)

        # Add custom insights
        risks = []
        precautions = []

        if risk > 70:
            risks.append("High cholesterol or BP detected")
            precautions.append("Consult a doctor immediately")
            precautions.append("Start heart-friendly diet")

        elif risk > 40:
            risks.append("Moderate heart risk")
            precautions.append("Exercise regularly")
            precautions.append("Reduce stress")

        else:
            risks.append("Low risk")
            precautions.append("Maintain healthy lifestyle")

        data = {
            "risk": risk,
            "level": f"{level} Risk",
            "risks": risks,
            "precautions": precautions
        }

        return render_template('result.html', data=data)

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    app.run(debug=True)
