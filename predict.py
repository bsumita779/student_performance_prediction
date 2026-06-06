import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

study_hours = float(input("Enter Study Hours: "))
attendance = float(input("Enter Attendance: "))
previous_score = float(input("Enter Previous Score: "))

prediction = model.predict(
    [[study_hours, attendance, previous_score]]
)

if prediction[0] == 1:
    print("\nPrediction: PASS")
else:
    print("\nPrediction: FAIL")