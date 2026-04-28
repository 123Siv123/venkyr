"""
Utility functions for Heart Disease Prediction System
"""

import json
import os
from datetime import datetime, timedelta

class PredictionUtils:
    """Utilities for handling predictions"""
    
    @staticmethod
    def format_prediction_result(prediction, probability, risk_factors):
        """Format prediction result with metadata"""
        return {
            'timestamp': datetime.now().isoformat(),
            'prediction': int(prediction),
            'confidence': float(max(probability)),
            'probability': {
                'healthy': float(probability[0]),
                'disease': float(probability[1])
            },
            'risk_factors': risk_factors
        }
    
    @staticmethod
    def get_statistics_summary(history):
        """Calculate summary statistics from history"""
        if not history:
            return {
                'total': 0,
                'disease_rate': 0,
                'average_confidence': 0,
                'recent_predictions': []
            }
        
        predictions = [p['data'] for p in history]
        total = len(predictions)
        disease_count = sum(1 for p in predictions if p.get('prediction') == 1)
        
        # Calculate average confidence
        avg_confidence = sum(p.get('confidence', 0) for p in predictions) / total if total > 0 else 0
        
        # Get recent predictions (last 5)
        recent = predictions[-5:] if len(predictions) >= 5 else predictions
        
        return {
            'total': total,
            'disease_count': disease_count,
            'healthy_count': total - disease_count,
            'disease_rate': (disease_count / total * 100) if total > 0 else 0,
            'average_confidence': avg_confidence,
            'recent_predictions': recent
        }
    
    @staticmethod
    def clean_old_records(history_file, days=30):
        """Remove records older than specified days"""
        if not os.path.exists(history_file):
            return 0
        
        try:
            with open(history_file, 'r') as f:
                history = json.load(f)
            
            cutoff_date = datetime.now() - timedelta(days=days)
            original_count = len(history)
            
            # Filter out old records
            history = [
                p for p in history
                if datetime.fromisoformat(p['timestamp']) > cutoff_date
            ]
            
            with open(history_file, 'w') as f:
                json.dump(history, f, indent=4)
            
            return original_count - len(history)
        except Exception as e:
            print(f"Error cleaning old records: {str(e)}")
            return 0

class HealthMetrics:
    """Health metric analysis and categorization"""
    
    # Risk categories for different metrics
    BLOOD_PRESSURE_CATEGORIES = {
        'normal': (0, 120, 80),
        'elevated': (120, 129, 80),
        'high_stage1': (130, 139, 89),
        'high_stage2': (140, 180, 120),
        'crisis': (180, 300, 120)
    }
    
    CHOLESTEROL_CATEGORIES = {
        'desirable': (0, 200),
        'borderline': (200, 240),
        'high': (240, 1000)
    }
    
    HEART_RATE_CATEGORIES = {
        'low': (0, 60),
        'normal': (60, 100),
        'elevated': (100, 120),
        'high': (120, 300)
    }
    
    @staticmethod
    def categorize_blood_pressure(systolic, diastolic):
        """Categorize blood pressure reading"""
        if systolic >= 180 or diastolic >= 120:
            return 'crisis', 'Hypertensive Crisis - Seek immediate care'
        elif systolic >= 140 or diastolic >= 90:
            return 'high_stage2', 'Stage 2 High Blood Pressure'
        elif systolic >= 130 or diastolic >= 89:
            return 'high_stage1', 'Stage 1 High Blood Pressure'
        elif systolic >= 120 and diastolic < 80:
            return 'elevated', 'Elevated Blood Pressure'
        else:
            return 'normal', 'Normal Blood Pressure'
    
    @staticmethod
    def categorize_cholesterol(level):
        """Categorize cholesterol level"""
        if level < 200:
            return 'desirable', 'Desirable cholesterol level'
        elif level < 240:
            return 'borderline', 'Borderline high cholesterol'
        else:
            return 'high', 'High cholesterol level'
    
    @staticmethod
    def categorize_heart_rate(rate):
        """Categorize resting heart rate"""
        if rate < 60:
            return 'low', 'Low resting heart rate'
        elif rate < 100:
            return 'normal', 'Normal resting heart rate'
        elif rate < 120:
            return 'elevated', 'Elevated resting heart rate'
        else:
            return 'high', 'High resting heart rate'
    
    @staticmethod
    def get_age_risk_group(age):
        """Determine age-based risk group"""
        if age < 30:
            return 'low_risk', 'Young adult'
        elif age < 40:
            return 'low_risk', 'Early middle age'
        elif age < 50:
            return 'moderate_risk', 'Middle age'
        elif age < 60:
            return 'high_risk', 'Older adult'
        else:
            return 'very_high_risk', 'Senior age'

class ModelMetrics:
    """Model performance metrics"""
    
    @staticmethod
    def calculate_risk_score(features):
        """Calculate overall risk score (0-100)"""
        score = 0
        
        # Age factor (0-20 points)
        age = features.get('Age', 0)
        if age >= 60:
            score += 20
        elif age >= 50:
            score += 15
        elif age >= 40:
            score += 10
        
        # Blood pressure factor (0-20 points)
        bp = features.get('RestingBP', 0)
        if bp >= 140:
            score += 20
        elif bp >= 130:
            score += 15
        elif bp >= 120:
            score += 10
        
        # Cholesterol factor (0-20 points)
        chol = features.get('Cholesterol', 0)
        if chol >= 240:
            score += 20
        elif chol >= 200:
            score += 10
        
        # Heart rate factor (0-15 points)
        max_hr = features.get('MaxHR', 0)
        if max_hr < 100:
            score += 15
        elif max_hr < 120:
            score += 10
        
        # ST depression factor (0-15 points)
        oldpeak = features.get('Oldpeak', 0)
        if oldpeak > 2:
            score += 15
        elif oldpeak > 1:
            score += 10
        
        # Chest pain factor (0-10 points)
        if features.get('ChestPainType', 0) == 0:  # Typical angina
            score += 10
        
        return min(score, 100)  # Cap at 100

# Export utilities
__all__ = ['PredictionUtils', 'HealthMetrics', 'ModelMetrics']
