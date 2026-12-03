from services.user import User
from services.alerting import Alerting
from services.database import Database
from services.banking_system import Bank
from services.issues import Issues
from services.transaction import Transaction


class Operation:

    @staticmethod
    def upiUserOperation():

        while True:
            print("\n========== UPI FRAUD DETECTION ==========")
            print("1. Signup")
            print("2. Login")
            print("3. Add Bank Details")
            print("4. Transaction")
            print("5. Report an Issue")
            print("6. Logout")
            print("7. Exit")

            option = input("Enter your option (1-7): ").strip()

            if option == '1':
                Operation.signupOperation()

            elif option == '2':
                Operation.loginOperation()

            elif option == '3':
                Bank.bankDetails()

            elif option == '4':
                Transaction.makePaymentNumber()

            elif option == '5':
                Issues.reportIssues()

            elif option == '6':
                User.doLogout()
                break

            elif option == '7':
                print("Thank you for using UPI Fraud Detection.")
                break

            else:
                print("Invalid option. Please try again.")

    @staticmethod
    def signupOperation():

        print("\n========== SIGNUP ==========")

        username = input("Username: ").strip()
        email_address = input("Email address: ").strip()
        password = input("Password: ")
        phone_number = input("Phone number: ").strip()
        location = input("Location: ").strip()

        registered_user = User.doSignup(
            username,
            email_address,
            password,
            phone_number,
            location
        )

        Alerting.signupSuccessMessage(registered_user)

    @staticmethod
    def loginOperation():

        print("\n========== LOGIN ==========")

        username = input("Username: ").strip()
        password = input("Password: ")

        logged_in_user = User.doLogin(username, password)

        Alerting.loginSuccessMessage(logged_in_user)

    @staticmethod
    def getID():

        db_connection = Database.getDBConnection()

        if db_connection is None:
            return 1

        try:
            last_user = db_connection.Credentials.find_one(
                sort=[('_id', -1)]
            )

            last_id = int(last_user['_id']) if last_user else 0

            return last_id + 1

        except Exception as e:
            print("Error getting ID: {}".format(e))
            return 1

    @staticmethod
    def addBankDetailsOperation():

        db_connection = Database.getDBConnection()

        if db_connection is None:
            print("Database connection unavailable.")
            return

        print("\n========== ADD BANK DETAILS ==========")

        username = input("Username: ").strip()

        if not username:
            print("Username cannot be empty.")
            return

        names = [
            "Kotak Mahindra Bank",
            "Indian Bank",
            "Indian Overseas Bank",
            "State Bank of India",
            "ICICI",
            "Maharashtra Bank",
            "Tamil Mercantile Bank",
            "Punjab Bank"
        ]

        print("Available banks:", names)

        bank_name = input("Bank name: ").strip()

        if bank_name not in names:
            print("Invalid bank name.")
            return

        ifsc_code = input("IFSC code: ").strip().upper()
        bank_branch = input("Bank branch: ").strip()

        if not ifsc_code or not bank_branch:
            print("Please enter valid bank details.")
            return

        try:
            new_id = Operation.getID()

            upi_id = "demo" + str(new_id) + "@upi"

            data = {
                "_id": new_id,
                "upi_id": upi_id,
                "username": username,
                "bank_name": bank_name,
                "ifsc_code": ifsc_code,
                "bank_branch": bank_branch,
                "account_type": "DEMO"
            }

            db_connection.Credentials.insert_one(data)

            print("\nBank details added successfully!")
            print("Demo UPI ID:", upi_id)

        except Exception as e:
            print("Unable to add bank details: {}".format(e))

    @staticmethod
    def generatePinOperation(upi_id):

        print("Demo mode: Real UPI PIN collection is disabled.")
        print("UPI ID:", upi_id)