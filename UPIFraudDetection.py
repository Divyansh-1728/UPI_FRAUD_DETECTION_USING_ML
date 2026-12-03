# Importing libraries
import sys
import time
import numpy as np
import pandas as pd 
import seaborn as sns
import matplotlib.pyplot as plt
from services.operation import Operation
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, roc_curve, roc_auc_score, accuracy_score, precision_score, recall_score, f1_score

def upiFraudDetectionOperation():
    Operation.upiUserOperation()

def modelEvaluateOperation():
    # Load dataset
    transaction_data = pd.read_csv("dataset/upi_dataset.csv")

    # Define categorical columns
    categorical_columns = ['transaction', 'transaction_status', 'payment_process','currency_code']

    # Splitting the data into features (X) and target variable (y)
    X = transaction_data[categorical_columns]
    y = transaction_data['transaction']

    # Splitting the dataset into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Label encoder
    label_encoder = LabelEncoder()
    for col in categorical_columns:
        X_train[col] = label_encoder.fit_transform(X_train[col])
        X_test[col] = label_encoder.transform(X_test[col])

    # Using pandas get_dummies function
    X_train = pd.get_dummies(X_train, columns=categorical_columns)
    X_test = pd.get_dummies(X_test, columns=categorical_columns)

    imputer = SimpleImputer(strategy='mean')
    X_train = imputer.fit_transform(X_train)
    X_test = imputer.transform(X_test)

    # Initialize the random forest classifier
    rfc_model = RandomForestClassifier(n_estimators=100, random_state=42)

    # Initialize the gradient boosting classifier
    gbc_model = GradientBoostingClassifier(n_estimators=100, random_state=42)

    # Initialize the Decision Tree Classifier
    dtc_model = DecisionTreeClassifier(random_state=42)

    # Train the model
    rfc_model.fit(X_train, y_train)
    gbc_model.fit(X_train, y_train)
    dtc_model.fit(X_train, y_train)

    # Make predictions on the test set
    rfc_model_prediction = rfc_model.predict(X_test)
    gbc_model_prediction = gbc_model.predict(X_test)
    dtc_model_prediction = dtc_model.predict(X_test)

    # Model evaluation accuracy score metrics
    rfc_model_accuracy = accuracy_score(y_test, rfc_model_prediction) * 100
    gbc_model_accuracy = accuracy_score(y_test, gbc_model_prediction) * 100
    dtc_model_accuracy = accuracy_score(y_test, dtc_model_prediction) * 100

   # Model evaluation precision score metrics
    rfc_precision = precision_score(y_test, rfc_model_prediction, pos_label=1)
    gbc_precision = precision_score(y_test, gbc_model_prediction, pos_label=1)
    dtc_precision = precision_score(y_test, dtc_model_prediction, pos_label=1)

   # Model evaluation recall score metrics
    rfc_recall = recall_score(y_test, rfc_model_prediction, pos_label=1)
    gbc_recall = recall_score(y_test, gbc_model_prediction, pos_label=1)
    dtc_recall = recall_score(y_test, dtc_model_prediction, pos_label=1)

   # Model evaluation f1 score metrics
    rfc_f1 = f1_score(y_test, rfc_model_prediction)
    gbc_f1 = f1_score(y_test, gbc_model_prediction)
    dtc_f1 = f1_score(y_test, dtc_model_prediction)

   # Model evaluation roc_auc score metrics
    rfc_roc_auc = roc_auc_score(y_test, rfc_model_prediction, labels=[1,0])
    gbc_roc_auc = roc_auc_score(y_test, gbc_model_prediction, labels=[1,0])
    dtc_roc_auc = roc_auc_score(y_test, dtc_model_prediction, labels=[1,0])

   # Model evaluation confusion matrix metrics
    rfc_conf_matrix = confusion_matrix(y_test, rfc_model_prediction)
    gbc_conf_matrix = confusion_matrix(y_test, gbc_model_prediction)
    dtc_conf_matrix = confusion_matrix(y_test, dtc_model_prediction)


    # Plotting Confusion Matrices
    def plot_confusion_matrix(matrix, title):
        plt.figure(figsize=(6, 4))
        sns.heatmap(matrix, annot=True, fmt='d', cmap='Blues')
        plt.title(title)
        plt.xlabel('Predicted')
        plt.ylabel('Actual')
        plt.show()

    # Plotting ROC AUC Curves
    def plot_roc_auc_curve(roc_auc_scores, model_names):
        plt.figure(figsize=(8, 6))
        for i in range(len(roc_auc_scores)):
            plt.plot([0, 1], [0, 1], linestyle='--', label='Random', color='grey')
            plt.plot(fpr[i], tpr[i], label=f'{model_names[i]} (AUC = {roc_auc_scores[i]:.2f})')
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('ROC AUC Curve')
        plt.legend()
        plt.show()

    # Retrieving necessary scores and matrices
    models = [rfc_model, gbc_model, dtc_model]
    model_names = ['Random Forest Classifier', 'Gradient Boosting Classifier', 'Decision Tree Classifier']
    model_predictions = [rfc_model_prediction, gbc_model_prediction, dtc_model_prediction]
    model_auc_scores = [rfc_roc_auc, gbc_roc_auc, dtc_roc_auc]

    conf_matrices = [rfc_conf_matrix, gbc_conf_matrix, dtc_conf_matrix]

    # Plotting confusion matrices for each model
    for i, matrix in enumerate(conf_matrices):
        plot_confusion_matrix(matrix, f'Confusion Matrix for {model_names[i]}')

    # Plotting ROC AUC curves for each model
    fpr, tpr, thresholds = [], [], []
    for model in models:
        model_probs = model.predict_proba(X_test)
        fpr_model, tpr_model, thresholds_model = roc_curve(y_test, model_probs[:, 1])
        fpr.append(fpr_model)
        tpr.append(tpr_model)
        thresholds.append(thresholds_model)

    plot_roc_auc_curve(model_auc_scores, model_names)

    print("Random Forest Classifier Metrics: ")
    print("Accuracy Score: {:.2f}%".format(rfc_model_accuracy))
    print("Precision Score: {:.4f}".format(rfc_precision))
    print("Recall Score: {:.4f}".format(rfc_recall))
    print("F1 Score: {:.4f}".format(rfc_f1))
    print("ROC AUC Score: {:.4f}".format(rfc_roc_auc))
    print("Confusion Matrix: ")
    print(rfc_conf_matrix)

    print("\nGradient Boosting Classifier Metrics: ")
    print("Accuracy Score: {:.2f}%".format(gbc_model_accuracy))
    print("Precision Score: {:.4f}".format(gbc_precision))
    print("Recall Score: {:.4f}".format(gbc_recall))
    print("F1 Score: {:.4f}".format(gbc_f1))
    print("ROC AUC Score: {:.4f}".format(gbc_roc_auc))
    print("Confusion Matrix: ")
    print(gbc_conf_matrix)

    print("\nDecision Tree Classifier Metrics: ")
    print("Accuracy Score: {:.2f}%".format(dtc_model_accuracy))
    print("Precision Score: {:.4f}".format(dtc_precision))
    print("Recall Score: {:.4f}".format(dtc_recall))
    print("F1 Score: {:.4f}".format(dtc_f1))
    print("ROC AUC Score: {:.4f}".format(dtc_roc_auc))
    print("Confusion Matrix:")
    print(dtc_conf_matrix)

if __name__ == '__main__':
    try:
        while True:
            print("UPI Fraud Detection using Machine Learning")
            print("1.Alerting Fraud Operation")
            print("2.Model Evaluation Operation")
            option = int(input("Enter your option(1/2): "))
            if option == 1:
                upiFraudDetectionOperation()
            elif option == 2:
                modelEvaluateOperation()
            else:
                print("Error: Invalid option")

            choice = input("Do you want to continue this process? (yes/no): ")
            if choice == 'yes':
                continue
            else:
                sys.exit(0)
    except Exception as e:
        print("Error: {}".format(e))

