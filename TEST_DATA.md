# Test Data Examples for Heart Disease Prediction

## Example 1: High Risk Patient
```json
{
  "Age": 65,
  "Sex": 1,
  "ChestPainType": 0,
  "RestingBP": 150,
  "Cholesterol": 280,
  "FastingBS": 1,
  "RestingECG": 1,
  "MaxHR": 90,
  "ExerciseAngina": 1,
  "Oldpeak": 3.5,
  "ST_Slope": 2
}
```
**Expected Result**: Heart Disease Detected (High confidence)
**Risk Factors**: Multiple (age, BP, cholesterol, low HR, ST depression)

---

## Example 2: Low Risk Patient
```json
{
  "Age": 35,
  "Sex": 0,
  "ChestPainType": 3,
  "RestingBP": 110,
  "Cholesterol": 180,
  "FastingBS": 0,
  "RestingECG": 0,
  "MaxHR": 160,
  "ExerciseAngina": 0,
  "Oldpeak": 0.0,
  "ST_Slope": 0
}
```
**Expected Result**: Healthy (High confidence)
**Risk Factors**: None or minimal

---

## Example 3: Moderate Risk Patient
```json
{
  "Age": 50,
  "Sex": 1,
  "ChestPainType": 1,
  "RestingBP": 130,
  "Cholesterol": 220,
  "FastingBS": 0,
  "RestingECG": 0,
  "MaxHR": 130,
  "ExerciseAngina": 0,
  "Oldpeak": 1.5,
  "ST_Slope": 1
}
```
**Expected Result**: Disease Risk (Moderate-High confidence)
**Risk Factors**: Age, borderline BP, high cholesterol, moderate ST depression

---

## Example 4: Senior with Atypical Presentation
```json
{
  "Age": 72,
  "Sex": 0,
  "ChestPainType": 2,
  "RestingBP": 120,
  "Cholesterol": 190,
  "FastingBS": 1,
  "RestingECG": 0,
  "MaxHR": 110,
  "ExerciseAngina": 1,
  "Oldpeak": 0.5,
  "ST_Slope": 0
}
```
**Expected Result**: Variable (depends on model)
**Risk Factors**: Age, exercise-induced angina, elevated fasting BS

---

## Parameter Value Reference

### Age
- Young: 25-40
- Middle: 40-60
- Senior: 60+

### Sex
- Female: 0
- Male: 1

### Chest Pain Type
- Typical Angina: 0
- Atypical Angina: 1
- Non-anginal Pain: 2
- Asymptomatic: 3

### Blood Pressure (mmHg)
- Normal: 90-120
- Elevated: 120-130
- High: 130+

### Cholesterol (mg/dL)
- Desirable: <200
- Borderline: 200-240
- High: >240

### Fasting Blood Sugar
- <120: 0
- >120: 1

### Resting ECG
- Normal: 0
- ST abnormality: 1
- LVH: 2

### Max Heart Rate (bpm)
- Low: 60-100
- Normal: 100-150
- High: 150+

### Exercise Induced Angina
- No: 0
- Yes: 1

### ST Depression (mm)
- None: 0
- Mild: 0-1
- Moderate: 1-2
- Severe: 2+

### ST Slope
- Upsloping: 0
- Flat: 1
- Downsloping: 2

---

## Testing Tips

1. **Test High Risk**: Use Example 1 to verify high-risk detection
2. **Test Low Risk**: Use Example 2 to verify healthy assessment
3. **Test Edge Cases**: Mix extreme and normal values
4. **Test Validation**: Try invalid inputs (outside ranges)
5. **Check History**: Submit multiple predictions and check statistics

---

## Using Test Data with API

```bash
# Test with curl
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Age": 65,
    "Sex": 1,
    "ChestPainType": 0,
    "RestingBP": 150,
    "Cholesterol": 280,
    "FastingBS": 1,
    "RestingECG": 1,
    "MaxHR": 90,
    "ExerciseAngina": 1,
    "Oldpeak": 3.5,
    "ST_Slope": 2
  }'
```

---

## Creating Custom Test Cases

To create your own test data:
1. Use realistic medical values from FEATURE_INFO in app.py
2. Mix known risk factors
3. Test edge cases (minimum and maximum values)
4. Verify predictions make clinical sense

---

## Validation Test Cases

| Test | Input | Expected | Result |
|------|-------|----------|--------|
| **Valid** | All parameters within range | Success | ✅ |
| **Out of Range** | Age=150 | Validation error | ✅ |
| **Missing Field** | No cholesterol value | Validation error | ✅ |
| **Invalid Type** | Age="text" | Validation error | ✅ |
| **Empty String** | Cholesterol="" | Validation error | ✅ |

---

Good luck testing! 💙
