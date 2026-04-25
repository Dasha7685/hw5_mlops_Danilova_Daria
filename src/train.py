import yaml
import joblib
import mlflow
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("Default")

with open("params.yaml", "r") as f:
    params = yaml.safe_load(f)

train_params = params["train"]

train_df = pd.read_csv("data/processed/train.csv")
test_df = pd.read_csv("data/processed/test.csv")

X_train = train_df.drop(columns=["target"])
y_train = train_df["target"]

X_test = test_df.drop(columns=["target"])
y_test = test_df["target"]

model = LogisticRegression(max_iter=train_params["max_iter"], random_state=train_params["random_state"])

with mlflow.start_run():
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

    joblib.dump(model, "model.pkl")

    mlflow.log_param("model", train_params["model"])
    mlflow.log_param("max_iter", train_params["max_iter"])
    mlflow.log_param("random_state", train_params["random_state"])

    mlflow.log_metric("accuracy", acc)
    mlflow.log_artifact("model.pkl")

    print(f"Accuracy: {acc}")