import pandas as pd
import random

data = []

for i in range(100):

    hours = random.randint(1, 10)
    attendance = random.randint(60, 100)
    previous = random.randint(40, 100)
    sleep = random.randint(5, 9)

    final = (
        hours * 4 +
        attendance * 0.3 +
        previous * 0.4 +
        sleep * 2
    )

    final = round(min(final, 100), 2)

    data.append([
        hours,
        attendance,
        previous,
        sleep,
        final
    ])

df = pd.DataFrame(data, columns=[
    "Hours_Studied",
    "Attendance",
    "Previous_Marks",
    "Sleep_Hours",
    "Final_Marks"
])

df.to_csv("data.csv", index=False)
print("100 student records generated successfully!")
