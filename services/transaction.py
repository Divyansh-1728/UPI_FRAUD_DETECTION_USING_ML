from services.alerting import Alerting
from services.database import Database


class Transaction:

    @staticmethod
    def getIDTransaction():
        db_connection = Database.getDBConnection()

        if db_connection is not None:
            try:
                last_user = db_connection.Transaction.find_one(
                    sort=[('_id', -1)]
                )

                last_id = int(last_user['_id']) if last_user else 0
                return last_id + 1

            except Exception as e:
                print("Transaction ID error:", e)

        return 1

    @staticmethod
    def getIDFraud():
        db_connection = Database.getDBConnection()

        if db_connection is not None:
            try:
                last_user = db_connection.Fraud.find_one(
                    sort=[('_id', -1)]
                )

                last_id = int(last_user['_id']) if last_user else 0
                return last_id + 1

            except Exception as e:
                print("Fraud ID error:", e)

        return 1

    @staticmethod
    def makePaymentNumber():

        print("\n========== TRANSACTION ==========")

        username = input("Username: ").strip()
        phone_number = input("Phone number (dummy number): ").strip()

        try:
            amount = float(input("Payment amount: "))
        except ValueError:
            print("Invalid payment amount.")
            return

        currency_code = input("Currency code (INR): ").strip().upper()

        if not username:
            print("Username cannot be empty.")
            return

        valid_phone = (
            phone_number.isdigit()
            and len(phone_number) == 10
        )

        valid_amount = (
            0 < amount < 1000000
        )

        valid_currency = currency_code == "INR"

        db_connection = Database.getDBConnection()

        if db_connection is None:
            Alerting.databaseConnectionErrorMessage()
            return

        try:

            if valid_phone and valid_amount and valid_currency:

                new_id = Transaction.getIDTransaction()

                transaction_data = {
                    "_id": new_id,
                    "username": username,
                    "transaction": "Success",
                    "amount": amount,
                    "currency_code": currency_code
                }

                db_connection.Transaction.insert_one(
                    transaction_data
                )

                Alerting.successMessage()

            else:

                new_id = Transaction.getIDFraud()

                fraud_data = {
                    "_id": new_id,
                    "username": username,
                    "amount": amount,
                    "currency_code": currency_code,
                    "transaction": "Flagged"
                }

                db_connection.Fraud.insert_one(
                    fraud_data
                )

                Alerting.fraudMessage()

        except Exception as e:
            print("Transaction processing error: {}".format(e))