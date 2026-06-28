import tkinter as tk
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("student_model.pkl")


# Prediction Function
def predict_marks():
    try:
        hours = float(hours_entry.get())
        attendance = float(attendance_entry.get())
        previous = float(previous_entry.get())
        sleep = float(sleep_entry.get())

        # Input Validation
        if hours < 0 or hours > 24:
            result_label.config(text="Hours should be between 0 and 24", fg="red")
            return

        if attendance < 0 or attendance > 100:
            result_label.config(text="Attendance should be between 0 and 100", fg="red")
            return

        if previous < 0 or previous > 100:
            result_label.config(text="Previous Marks should be between 0 and 100", fg="red")
            return

        if sleep < 0 or sleep > 24:
            result_label.config(text="Sleep Hours should be between 0 and 24", fg="red")
            return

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

        # Grade Prediction
        if predicted_marks >= 90:
            grade = "A+"
        elif predicted_marks >= 80:
            grade = "A"
        elif predicted_marks >= 70:
            grade = "B"
        elif predicted_marks >= 60:
            grade = "C"
        elif predicted_marks >= 50:
            grade = "D"
        else:
            grade = "Fail"

        result_label.config(
            text=f"Predicted Marks : {predicted_marks}\nGrade : {grade}",
            fg="blue"
        )

    except ValueError:
        result_label.config(text="Please enter valid numbers.", fg="red")


# ---------------- GUI ----------------

window = tk.Tk()
window.title("Student Performance Prediction")
window.geometry("500x500")
window.configure(bg="#EAF4FC")

# Heading
heading = tk.Label(
    window,
    text="Student Performance Prediction",
    font=("Arial", 16, "bold"),
    bg="#EAF4FC",
    fg="darkblue"
)
heading.pack(pady=10)

# Hours Studied
tk.Label(
    window,
    text="Hours Studied",
    font=("Arial", 12, "bold"),
    bg="#EAF4FC"
).pack(pady=5)

hours_entry = tk.Entry(window, font=("Arial", 12), width=25)
hours_entry.pack()

# Attendance
tk.Label(
    window,
    text="Attendance",
    font=("Arial", 12, "bold"),
    bg="#EAF4FC"
).pack(pady=5)

attendance_entry = tk.Entry(window, font=("Arial", 12), width=25)
attendance_entry.pack()

# Previous Marks
tk.Label(
    window,
    text="Previous Marks",
    font=("Arial", 12, "bold"),
    bg="#EAF4FC"
).pack(pady=5)

previous_entry = tk.Entry(window, font=("Arial", 12), width=25)
previous_entry.pack()

# Sleep Hours
tk.Label(
    window,
    text="Sleep Hours",
    font=("Arial", 12, "bold"),
    bg="#EAF4FC"
).pack(pady=5)

sleep_entry = tk.Entry(window, font=("Arial", 12), width=25)
sleep_entry.pack()

# Predict Button
predict_button = tk.Button(
    window,
    text="Predict Marks",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=predict_marks
)
predict_button.pack(pady=20)

# Result Label
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 14, "bold"),
    bg="#EAF4FC",
    fg="blue"
)
result_label.pack()

window.mainloop()