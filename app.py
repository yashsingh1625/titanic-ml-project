from flask import Flask, render_template, request
import joblib
from titanic_ml_project.dataset import load_data
from titanic_ml_project.features import preprocess_data
from titanic_ml_project.modeling.train import train_model

app = Flask(__name__)

# Train model and save
data = load_data()
data = preprocess_data(data)

model, accuracy = train_model(data)


@app.route('/')
def home():
    return render_template('index.html', accuracy=round(accuracy*100,2))


@app.route('/predict', methods=['POST'])
def predict():

    pclass = int(request.form['pclass'])
    sex = int(request.form['sex'])
    age = float(request.form['age'])
    fare = float(request.form['fare'])

    data = [[pclass, sex, age, fare]]

    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Survived"
    else:
        result = "Not Survived"

    return render_template(
        'index.html',
        prediction_text=result,
        accuracy=round(accuracy*100,2)
    )


if __name__ == "__main__":
    app.run(debug=True)