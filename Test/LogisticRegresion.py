# =====================================================
# COMPLETE LOGISTIC REGRESSION PROJECT
# Includes ALL topics you learned
# =====================================================

# -------------------------------
# 1. IMPORT LIBRARIES
# -------------------------------

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    log_loss
)

# =====================================================
# 2. LOAD DATASET
# =====================================================

# Read the CSV file
df = pd.read_csv('students.csv')

print('===== DATASET =====')
print(df.head())
print('\\nTotal rows:', len(df))

# =====================================================
# 3. CLASSIFICATION & BINARY CLASSIFICATION
# =====================================================

# X = Features (input)
X = df[['hours_studied', 'attendance_percentage']]

# y = Target (output)
# 0 = Fail
# 1 = Pass
y = df['pass_exam']

print('\\n===== BINARY CLASSIFICATION =====')
print('Classes:', y.unique())

# =====================================================
# 4. TRAIN-TEST SPLIT
# =====================================================

# WHY?
# Train on one part, test on unseen data.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,      # 25% for testing
    random_state=42,     # Same result every run
    stratify=y           # Keep class balance
)

print('\\n===== TRAIN TEST SPLIT =====')
print('Train samples:', len(X_train))
print('Test samples :', len(X_test))

# =====================================================
# 5. PIPELINE + STANDARD SCALER
# =====================================================

# WHY SCALER?
# Features have different ranges.
# Scaling helps optimization.

# WHY PIPELINE?
# Prevents data leakage and is production-ready.

pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('logreg', LogisticRegression())
])

# =====================================================
# 6. TRAIN THE MODEL
# =====================================================

# During fit():
# 1. Features are scaled
# 2. Model computes z = wx + b
# 3. Sigmoid converts z -> probability
# 4. Cross-Entropy loss is minimized

pipeline.fit(X_train, y_train)

print('\\n===== MODEL TRAINED =====')

# =====================================================
# 7. LOGISTIC REGRESSION FORMULA
# =====================================================

model = pipeline.named_steps['logreg']

weights = model.coef_[0]
bias = model.intercept_[0]

print('\\n===== LOGISTIC REGRESSION FORMULA =====')
print(f'w1 (hours)      = {weights[0]:.4f}')
print(f'w2 (attendance) = {weights[1]:.4f}')
print(f'bias            = {bias:.4f}')

print('\\nFormula:')
print(f'z = ({weights[0]:.4f} * x1) + ({weights[1]:.4f} * x2) + ({bias:.4f})')

# =====================================================
# 8. DECISION BOUNDARY
# =====================================================

# Decision Boundary occurs when:
# z = 0

print('\\n===== DECISION BOUNDARY =====')
print(f'{weights[0]:.4f}*x1 + {weights[1]:.4f}*x2 + {bias:.4f} = 0')

print('\\nInterpretation:')
print('z > 0  -> PASS (Class 1)')
print('z < 0  -> FAIL (Class 0)')
print('z = 0  -> On the boundary')

# =====================================================
# 9. PREDICT vs PREDICT_PROBA
# =====================================================

# predict() -> Final class
y_pred = pipeline.predict(X_test)

# predict_proba() -> Probability for each class
y_prob = pipeline.predict_proba(X_test)

print('\\n===== PREDICT vs PREDICT_PROBA =====')

for i in range(len(X_test)):
    student = X_test.iloc[i]

    print(f'\\nStudent {i+1}')
    print(f'Hours      : {student["hours_studied"]}')
    print(f'Attendance : {student["attendance_percentage"]}')

    print(f'P(Fail=0)  : {y_prob[i][0]:.4f}')
    print(f'P(Pass=1)  : {y_prob[i][1]:.4f}')

    print(f'Predicted  : {y_pred[i]}')
    print(f'Actual     : {y_test.iloc[i]}')

# =====================================================
# 10. SIGMOID FUNCTION (MANUAL)
# =====================================================

print('\\n===== MANUAL SIGMOID CALCULATION =====')

# Example student
sample = pd.DataFrame({
    'hours_studied': [6],
    'attendance_percentage': [70]
})

# Scale the sample
scaled_sample = pipeline.named_steps['scaler'].transform(sample)

# Logistic formula
z = np.dot(scaled_sample, weights) + bias

# Sigmoid function
sigmoid = 1 / (1 + np.exp(-z))

print('Scaled features:', scaled_sample[0])
print(f'z = {z[0]:.4f}')
print(f'Sigmoid(z) = {sigmoid[0]:.4f}')

# =====================================================
# 11. CLASSIFICATION THRESHOLD
# =====================================================

threshold = 0.5

print('\\n===== THRESHOLD =====')
print('Threshold =', threshold)

if sigmoid[0] >= threshold:
    print('Prediction = PASS (1)')
else:
    print('Prediction = FAIL (0)')

# =====================================================
# 12. CROSS-ENTROPY / LOG LOSS
# =====================================================

# This is the loss minimized during training.

loss = log_loss(y_test, y_prob)

print('\\n===== CROSS-ENTROPY LOSS =====')
print(f'Log Loss = {loss:.4f}')

print('\\nMeaning:')
print('0     = Perfect')
print('Low   = Good')
print('High  = Poor')

# =====================================================
# 13. MODEL EVALUATION
# =====================================================

accuracy = accuracy_score(y_test, y_pred)

print('\\n===== ACCURACY =====')
print(f'Accuracy = {accuracy:.2%}')

# =====================================================
# 14. CONFUSION MATRIX
# =====================================================

cm = confusion_matrix(y_test, y_pred)

print('\\n===== CONFUSION MATRIX =====')
print(cm)

# Matrix layout:
# [[TN FP]
#  [FN TP]]

tn, fp, fn, tp = cm.ravel()

print('\\nTN (True Negative) :', tn)
print('FP (False Positive):', fp)
print('FN (False Negative):', fn)
print('TP (True Positive) :', tp)

# =====================================================
# 15. CLASSIFICATION REPORT
# =====================================================

print('\\n===== CLASSIFICATION REPORT =====')
print(classification_report(y_test, y_pred))

# =====================================================
# 16. REAL PRODUCTION PREDICTION
# =====================================================

print('\\n===== NEW STUDENT PREDICTION =====')

new_student = pd.DataFrame({
    'hours_studied': [5],
    'attendance_percentage': [67]
})

# Probability
pass_probability = pipeline.predict_proba(new_student)[0][1]

# Final class
final_prediction = pipeline.predict(new_student)[0]

print('Input:')
print(new_student)

print(f'\\nProbability of PASS = {pass_probability:.4f}')

if final_prediction == 1:
    print('FINAL RESULT = PASS')
else:
    print('FINAL RESULT = FAIL')

# =====================================================
# 17. WHAT THE MODEL LEARNED
# =====================================================

print('\\n===== MODEL INTERPRETATION =====')

if weights[0] > 0:
    print('More study hours increase pass probability.')

if weights[1] > 0:
    print('Higher attendance increases pass probability.')

print('\\nThis is a complete real-world Logistic Regression ML pipeline.')




import numpy as np
from sklearn.linear_model import LogisticRegression

