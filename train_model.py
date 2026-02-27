from titanic_ml_project.dataset import load_data
from titanic_ml_project.features import preprocess_data
from titanic_ml_project.modeling.train import train_model
from titanic_ml_project.modeling.predict import predict_survival

print("Starting training script...")

# Load data
data = load_data()
print("Data loaded:", data.shape)

# Preprocess data
data = preprocess_data(data)

# Train model
model = train_model(data)

# Predict
predict_survival(model)