import numpy as np
import pandas as pd
from flask import Flask, request, render_template, jsonify
import pickle
import json
from datetime import datetime
import os
import logging

# Setup logging
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

app = Flask(__name__)

# Load model with error handling
try:
    model = pickle.load(open('model.pkl', 'rb'))
    logging.info("Model loaded successfully")
except Exception as e:
    logging.error(f"Error loading model: {str(e)}")
    model = None

# Feature names and info
FEATURE_NAMES = ['Age', 'Sex', 'ChestPainType', 'RestingBP', 'Cholesterol', 
                 'FastingBS', 'RestingECG', 'MaxHR', 'ExerciseAngina', 'Oldpeak', 'ST_Slope']

FEATURE_INFO = {
    'Age': {'min': 28, 'max': 77, 'unit': 'years'},
    'Sex': {'min': 0, 'max': 1, 'unit': '0=Female, 1=Male'},
    'ChestPainType': {'min': 0, 'max': 3, 'unit': '0=Typical, 1=Atypical, 2=Non-anginal, 3=Asymptomatic'},
    'RestingBP': {'min': 0, 'max': 200, 'unit': 'mmHg'},
    'Cholesterol': {'min': 0, 'max': 603, 'unit': 'mg/dL'},
    'FastingBS': {'min': 0, 'max': 1, 'unit': '0=<120, 1=>120 mg/dL'},
    'RestingECG': {'min': 0, 'max': 2, 'unit': '0=Normal, 1=ST, 2=LVH'},
    'MaxHR': {'min': 60, 'max': 202, 'unit': 'bpm'},
    'ExerciseAngina': {'min': 0, 'max': 1, 'unit': '0=No, 1=Yes'},
    'Oldpeak': {'min': -2.6, 'max': 6.2, 'unit': 'mm'},
    'ST_Slope': {'min': 0, 'max': 2, 'unit': '0=Up, 1=Flat, 2=Down'}
}

# Prediction history storage
PREDICTIONS_FILE = 'predictions_history.json'

def load_predictions_history():
    """Load prediction history from JSON file"""
    if os.path.exists(PREDICTIONS_FILE):
        try:
            with open(PREDICTIONS_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_prediction(prediction_data):
    """Save prediction to history"""
    try:
        history = load_predictions_history()
        history.append({
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'data': prediction_data
        })
        with open(PREDICTIONS_FILE, 'w') as f:
            json.dump(history, f, indent=4)
    except Exception as e:
        logging.error(f"Error saving prediction: {str(e)}")

def validate_input(input_dict):
    """Validate input features"""
    errors = []
    
    try:
        for feature_name in FEATURE_NAMES:
            if feature_name not in input_dict:
                errors.append(f"Missing feature: {feature_name}")
            else:
                value = float(input_dict[feature_name])
                info = FEATURE_INFO[feature_name]
                
                if value < info['min'] or value > info['max']:
                    errors.append(f"{feature_name} must be between {info['min']} and {info['max']}")
    except ValueError as e:
        errors.append(f"Invalid input format: {str(e)}")
    
    return errors

def get_risk_assessment(features, prediction, confidence):
    """Generate detailed risk assessment"""
    risk_factors = []
    
    age = features['Age']
    resting_bp = features['RestingBP']
    cholesterol = features['Cholesterol']
    max_hr = features['MaxHR']
    oldpeak = features['Oldpeak']
    chest_pain = features['ChestPainType']
    
    # Risk factor analysis
    if age > 60:
        risk_factors.append("High age (>60 years)")
    if resting_bp > 140:
        risk_factors.append("High resting blood pressure (>140 mmHg)")
    if cholesterol > 240:
        risk_factors.append("High cholesterol (>240 mg/dL)")
    if max_hr < 100:
        risk_factors.append("Low maximum heart rate achieved")
    if oldpeak > 2:
        risk_factors.append("Significant ST depression (>2mm)")
    if chest_pain == 0:  # Typical angina
        risk_factors.append("Typical angina chest pain")
    
    return {
        'risk_factors': risk_factors,
        'risk_level': 'High' if confidence > 0.7 else 'Moderate' if confidence > 0.5 else 'Low'
    }

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for prediction"""
    try:
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        # Get input data
        data = request.get_json() if request.is_json else request.form.to_dict()
        
        # Validate input
        errors = validate_input(data)
        if errors:
            logging.warning(f"Validation errors: {errors}")
            return jsonify({'errors': errors}), 400
        
        # Prepare features
        input_features = [float(data[feature]) for feature in FEATURE_NAMES]
        features_array = np.array(input_features).reshape(1, -1)
        
        # Make prediction
        prediction = model.predict(features_array)[0]
        
        # Get probability if available
        try:
            probability = model.predict_proba(features_array)[0]
            confidence = max(probability)
        except:
            confidence = 0.5
            probability = [0.5, 0.5]
        
        # Get risk assessment
        features_dict = {FEATURE_NAMES[i]: input_features[i] for i in range(len(FEATURE_NAMES))}
        risk_assessment = get_risk_assessment(features_dict, prediction, confidence)
        
        # Prepare response
        result = {
            'prediction': int(prediction),
            'status': 'Heart Disease Detected' if prediction == 1 else 'Healthy',
            'confidence': float(confidence),
            'probability_healthy': float(probability[0]),
            'probability_disease': float(probability[1]),
            'risk_factors': risk_assessment['risk_factors'],
            'risk_level': risk_assessment['risk_level'],
            'recommendation': 'Please consult a cardiologist immediately' if prediction == 1 else 'Continue regular health checkups'
        }
        
        # Save prediction
        save_prediction(result)
        logging.info(f"Prediction made: {result['status']}")
        
        return jsonify(result), 200
    
    except Exception as e:
        logging.error(f"Prediction error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get prediction history"""
    try:
        history = load_predictions_history()
        return jsonify(history), 200
    except Exception as e:
        logging.error(f"Error retrieving history: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/features', methods=['GET'])
def get_features_info():
    """Get feature information for frontend"""
    return jsonify(FEATURE_INFO), 200

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get statistics from prediction history"""
    try:
        history = load_predictions_history()
        if not history:
            return jsonify({'total': 0, 'disease': 0, 'healthy': 0}), 200
        
        predictions = [p['data'] for p in history]
        total = len(predictions)
        disease_count = sum(1 for p in predictions if p['prediction'] == 1)
        healthy_count = total - disease_count
        
        stats = {
            'total_predictions': total,
            'disease_count': disease_count,
            'healthy_count': healthy_count,
            'disease_percentage': (disease_count / total * 100) if total > 0 else 0,
            'average_confidence': np.mean([p['confidence'] for p in predictions]) if predictions else 0
        }
        
        return jsonify(stats), 200
    except Exception as e:
        logging.error(f"Error calculating stats: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/export/csv', methods=['GET'])
def export_csv():
    """Export prediction history as CSV"""
    try:
        history = load_predictions_history()
        if not history:
            return jsonify({'error': 'No data to export'}), 400
        
        # Create CSV content
        csv_content = "Assessment_ID,Date_Time,Age,Sex,Prediction,Status,Confidence,Risk_Level\n"
        for idx, record in enumerate(history, 1):
            d = record['data']
            timestamp = record['timestamp']
            csv_content += f"{idx},{timestamp},--,--,{d['prediction']},{d.get('status', 'Unknown')},{d['confidence']:.2f},{d['risk_level']}\n"
        
        return csv_content, 200, {'Content-Disposition': 'attachment; filename=assessment_history.csv', 'Content-Type': 'text/csv'}
    except Exception as e:
        logging.error(f"Export error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/system/info', methods=['GET'])
def system_info():
    """Get system information and statistics"""
    try:
        history = load_predictions_history()
        predictions = [p['data'] for p in history]
        
        if not predictions:
            return jsonify({
                'system_version': '2.1 Professional',
                'total_assessments': 0,
                'disease_rate': 0,
                'system_status': 'Ready',
                'model_status': 'Loaded' if model else 'Error',
                'last_assessment': None
            }), 200
        
        disease_count = sum(1 for p in predictions if p['prediction'] == 1)
        total = len(predictions)
        
        return jsonify({
            'system_version': '2.1 Professional',
            'total_assessments': total,
            'disease_rate': (disease_count / total * 100) if total > 0 else 0,
            'system_status': 'Operational',
            'model_status': 'Loaded' if model else 'Error',
            'last_assessment': history[-1]['timestamp'] if history else None,
            'system_uptime': 'Active',
            'database_status': 'Healthy'
        }), 200
    except Exception as e:
        logging.error(f"System info error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/assessment/clear-history', methods=['POST'])
def clear_history():
    """Clear all assessment history (admin function)"""
    try:
        if os.path.exists(PREDICTIONS_FILE):
            os.remove(PREDICTIONS_FILE)
            logging.warning("Assessment history cleared")
            return jsonify({'message': 'Assessment history cleared successfully'}), 200
        return jsonify({'message': 'No history to clear'}), 200
    except Exception as e:
        logging.error(f"Error clearing history: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/health-check', methods=['GET'])
def health_check():
    """Health check endpoint for monitoring"""
    try:
        model_status = 'healthy' if model else 'error'
        file_status = 'healthy' if os.path.exists(PREDICTIONS_FILE) else 'warning'
        
        return jsonify({
            'status': 'operational',
            'timestamp': datetime.now().isoformat(),
            'components': {
                'api': 'healthy',
                'model': model_status,
                'database': file_status,
                'logging': 'healthy'
            },
            'version': '2.1'
        }), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found', 'status': 404}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    logging.error(f"Server error: {str(error)}")
    return jsonify({'error': 'Internal server error', 'status': 500}), 500

if __name__ == "__main__":
    logging.info("CardioVascular PRO v2.1 Starting...")
    logging.info("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
