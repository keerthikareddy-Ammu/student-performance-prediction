import pandas as pd
import joblib

# Load the saved model
model = joblib.load("student_model.pkl")

# Take input from user
hours = float(input("Enter Hours Studied: "))
attendance = float(input("Enter Attendance: "))
previous = float(input("Enter Previous Marks: "))
sleep = float(input("Enter Sleep Hours: "))

# Create DataFrame
new_student = pd.DataFrame({
    'Hours_Studied': [hours],
    'Attendance': [attendance],
    'Previous_Marks': [previous],
    'Sleep_Hours': [sleep]
})

# Predict
prediction = model.predict(new_student)

predicted_marks = min(max(round(prediction[0], 2), 0), 100)

print("\nPredicted Final Marks:", predicted_marks)