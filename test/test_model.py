import joblib

def test_student_pass():
    model = joblib.load("model/model.pkl")

    prediction = model.pedict([[7]])

    assert prediction[0] == 1