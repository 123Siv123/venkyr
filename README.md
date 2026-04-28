# Heart Disease Risk Prediction System

A professional web-based machine learning application for predicting heart disease risk using clinical parameters and advanced risk assessment algorithms.

## 🎯 Features

### Backend Features
- **Advanced ML Predictions**: Uses trained machine learning model for accurate risk assessment
- **Input Validation**: Comprehensive validation for all health parameters
- **Confidence Scoring**: Displays prediction confidence and probability breakdown
- **Risk Assessment**: Analyzes multiple risk factors and provides detailed evaluation
- **Prediction History**: Stores all predictions with timestamps in JSON database
- **RESTful API**: Clean API endpoints for easy integration
- **Error Handling**: Robust error handling with informative messages
- **Logging**: Complete activity logging for debugging and monitoring

### Frontend Features
- **Modern UI/UX**: Professional gradient design with smooth animations
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Real-time Validation**: Client-side form validation with helpful hints
- **Interactive Results**: Visual confidence meters and risk factor display
- **Statistics Dashboard**: Real-time statistics from prediction history
- **Information Cards**: Helpful tips and guidelines for health metrics
- **Accessibility**: Font Awesome icons and clear information hierarchy

## 📋 Requirements

- Python 3.8+
- pip or conda package manager
- Modern web browser

## 🚀 Installation

### 1. Clone or Download Project
```bash
cd "Heart Disease"
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Ensure Model File Exists
Make sure `model.pkl` is in the project root directory. If not, train using `main_NB.py`:
```bash
python main_NB.py
```

## 🏃 Running the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## 📊 Health Parameters

### Age (years)
- **Range**: 28-77 years
- **Description**: Patient's age in years

### Sex
- **0**: Female
- **1**: Male

### Chest Pain Type
- **0**: Typical Angina
- **1**: Atypical Angina
- **2**: Non-anginal Pain
- **3**: Asymptomatic

### Resting Blood Pressure (mmHg)
- **Range**: 0-200 mmHg
- **Normal**: < 120 mmHg
- **Elevated**: 120-129 and < 80
- **High**: ≥ 130/80

### Cholesterol (mg/dL)
- **Range**: 0-603 mg/dL
- **Desirable**: < 200 mg/dL
- **Borderline High**: 200-239 mg/dL
- **High**: ≥ 240 mg/dL

### Fasting Blood Sugar
- **0**: < 120 mg/dL
- **1**: > 120 mg/dL

### Resting ECG
- **0**: Normal
- **1**: ST-T Abnormality
- **2**: LVH (Left Ventricular Hypertrophy)

### Max Heart Rate (bpm)
- **Range**: 60-202 bpm
- **Description**: Maximum heart rate achieved during exercise

### Exercise Induced Angina
- **0**: No
- **1**: Yes

### ST Depression (Oldpeak)
- **Range**: -2.6 to 6.2 mm
- **Description**: ST segment depression induced by exercise

### ST Slope
- **0**: Upsloping
- **1**: Flat
- **2**: Downsloping

## 🔌 API Endpoints

### 1. Get Prediction
**POST** `/api/predict`

**Request Body**:
```json
{
  "Age": 55,
  "Sex": 1,
  "ChestPainType": 0,
  "RestingBP": 140,
  "Cholesterol": 250,
  "FastingBS": 0,
  "RestingECG": 1,
  "MaxHR": 150,
  "ExerciseAngina": 0,
  "Oldpeak": 2.3,
  "ST_Slope": 1
}
```

**Response**:
```json
{
  "prediction": 1,
  "status": "Heart Disease Detected",
  "confidence": 0.85,
  "probability_healthy": 0.15,
  "probability_disease": 0.85,
  "risk_factors": [
    "High age (>60 years)",
    "High resting blood pressure (>140 mmHg)"
  ],
  "risk_level": "High",
  "recommendation": "Please consult a cardiologist immediately"
}
```

### 2. Get Statistics
**GET** `/api/stats`

**Response**:
```json
{
  "total_predictions": 10,
  "disease_count": 6,
  "healthy_count": 4,
  "disease_percentage": 60.0,
  "average_confidence": 0.82
}
```

### 3. Get Feature Information
**GET** `/api/features`

**Response**: Returns detailed information about all health parameters

### 4. Get Prediction History
**GET** `/api/history`

**Response**: Returns array of all predictions with timestamps

## 📁 Project Structure

```
Heart Disease/
├── app.py                          # Main Flask application
├── model.pkl                       # Trained ML model
├── heart.csv                       # Dataset
├── main_NB.py                      # Model training script
├── requirements.txt                # Python dependencies
├── predictions_history.json        # Prediction history database
├── app.log                         # Application logs
├── static/
│   └── image/                      # Static images
└── templates/
    └── index.html                  # Main UI template
```

## 🔍 Key Improvements Made

### Backend
✅ Added input validation for all parameters
✅ Implemented error handling with try-except blocks
✅ Created RESTful API endpoints
✅ Added prediction history storage
✅ Implemented confidence scoring
✅ Added detailed risk factor analysis
✅ Implemented logging system
✅ Added statistics calculation

### Frontend
✅ Complete UI redesign with modern gradient design
✅ Professional color scheme and typography
✅ Responsive design for all devices
✅ Real-time form validation with helpful hints
✅ Visual confidence meters and progress bars
✅ Risk factor display with icons
✅ Statistics dashboard
✅ Smooth animations and transitions
✅ Improved accessibility with Font Awesome icons

## ⚠️ Disclaimer

**This application is for informational and educational purposes only.** It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult with a qualified healthcare provider for proper medical evaluation and treatment planning.

## 📝 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements.

## 📞 Support

For issues or questions, please check the application logs in `app.log` for detailed error information.

---

**Last Updated**: April 2024
**Version**: 2.0 (Improved)
