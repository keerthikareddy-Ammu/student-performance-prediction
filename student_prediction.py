import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
data=pd.read_csv("data.csv")
X=data[['Hours_Studied','Attendance','Previous_Marks','Sleep_Hours']]
y=data['Final_Marks']
model=LinearRegression()
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)
model.fit(X_train, y_train)
joblib.dump(model, "student_model.pkl")
print("Model saved successfully!")
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
print("Mean Absolute Error:", round(mae,2))
hours = float(input("Enter Hours Studied: "))
attendance = float(input("Enter Attendance: "))
previous = float(input("Enter Previous Marks: "))
sleep = float(input("Enter Sleep Hours: "))
new_student = pd.DataFrame({
    'Hours_Studied': [hours],
    'Attendance': [attendance],
    'Previous_Marks': [previous],
    'Sleep_Hours': [sleep]
})
prediction = model.predict(new_student)
predicted_marks = min(max(round(prediction[0], 2), 0), 100)

print("\nPredicted Final Marks:", predicted_marks)