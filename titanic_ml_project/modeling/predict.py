def predict_survival(model):

    print("\nEnter Passenger Details")

    pclass = int(input("Passenger Class (1-3): "))
    sex = int(input("Sex (0=Male, 1=Female): "))
    age = float(input("Age: "))
    fare = float(input("Fare: "))

    # Input for model
    data = [[pclass, sex, age, fare]]

    prediction = model.predict(data)

    if prediction[0] == 1:
        print("Prediction: Survived")
    else:
        print("Prediction: Not Survived")