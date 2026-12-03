from flask import Flask, render_template, request
import pandas as pd
import joblib
import os
from datetime import datetime

from services.database import Database

app = Flask(__name__)

# Load trained Random Forest model
model = joblib.load("random_forest_model.pkl")


# ==============================
# HOME / DASHBOARD
# ==============================

@app.route("/")
def home():

    dataset_path = os.path.join("dataset", "paysim dataset.csv")

    df = pd.read_csv(dataset_path)

    total_transactions = len(df)
    fraud_transactions = int(df["isFraud"].sum())
    genuine_transactions = total_transactions - fraud_transactions

    return render_template(
        "index.html",
        total_transactions=total_transactions,
        fraud_transactions=fraud_transactions,
        genuine_transactions=genuine_transactions
    )


# ==============================
# TRANSACTION FORM
# ==============================

@app.route("/transaction")
def transaction():

    return render_template("transaction.html")


# ==============================
# TRANSACTION HISTORY
# ==============================

@app.route("/history")
def history():

    db = Database.getDBConnection()

    if db is None:
        return "Database connection failed!"

    collection = db["Transaction"]

    # Get latest 100 transactions
    transactions = list(
        collection.find().sort("created_at", -1).limit(100)
    )

    # Calculate statistics
    total = collection.count_documents({})
    fraud = collection.count_documents({"status": "fraud"})
    genuine = collection.count_documents({"status": "genuine"})

    return render_template(
        "history.html",
        transactions=transactions,
        total=total,
        fraud=fraud,
        genuine=genuine
    )


# ==============================
# FRAUD PREDICTION
# ==============================

@app.route("/predict", methods=["POST"])
def predict():

    try:
        # 1. Get transaction details
        data = {
            "step": int(request.form["step"]),
            "type": request.form["type"],
            "amount": float(request.form["amount"]),
            "oldbalanceOrg": float(request.form["oldbalanceOrg"]),
            "oldbalanceDest": float(request.form["oldbalanceDest"])
        }

        # 2. Convert input into DataFrame
        input_data = pd.DataFrame([data])

        # 3. Make ML prediction
        prediction = int(model.predict(input_data)[0])

        if prediction == 1:
            result = "Potential Fraud Detected"
            status = "fraud"
        else:
            result = "Genuine Transaction"
            status = "genuine"

        # 4. Save transaction in MongoDB
        db = Database.getDBConnection()

        if db is not None:

            transaction_record = {
                **data,
                "prediction": prediction,
                "result": result,
                "status": status,
                "created_at": datetime.now()
            }

            db["Transaction"].insert_one(transaction_record)

            print("Transaction saved successfully in MongoDB!")

        else:
            print("MongoDB connection unavailable. Transaction not saved.")

        # 5. Display result
        return render_template(
            "result.html",
            result=result,
            status=status
        )

    except Exception as e:
        return f"Prediction Error: {str(e)}"


# ==============================
# RUN APPLICATION
# ==============================

if __name__ == "__main__":
    app.run(debug=True)