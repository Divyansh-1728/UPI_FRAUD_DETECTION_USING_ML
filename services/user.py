from services.database import Database
from services.alerting import Alerting
from werkzeug.security import generate_password_hash, check_password_hash


class User:

    is_logged_in = False

    @staticmethod
    def getID():

        db_connection = Database.getDBConnection()

        if db_connection is None:
            return 1

        try:
            last_user = db_connection.Authenticate.find_one(
                sort=[('_id', -1)]
            )

            last_id = int(last_user['_id']) if last_user else 0

            return last_id + 1

        except Exception as e:
            print("Error getting user ID:", e)
            return 1

    @staticmethod
    def doSignup(username, email_address, password, phone_number, location):

        db_connection = Database.getDBConnection()

        if db_connection is None:
            Alerting.databaseConnectionErrorMessage()
            return False

        username = username.strip()
        email_address = email_address.strip().lower()
        phone_number = phone_number.strip()
        location = location.strip()

        if not all([username, email_address, password, phone_number, location]):
            print("Please provide all user information.")
            return False

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return False

        if '@' not in email_address:
            print("Please enter a valid email address.")
            return False

        if not phone_number.isdigit() or len(phone_number) != 10:
            print("Please enter a valid 10-digit phone number.")
            return False

        try:

            existing_user = db_connection.Authenticate.find_one({
                "$or": [
                    {"username": username},
                    {"email_address": email_address}
                ]
            })

            if existing_user:
                print("Username or email already registered.")
                return False

            new_id = User.getID()

            hashed_password = generate_password_hash(password)

            user_data = {
                "_id": new_id,
                "username": username,
                "email_address": email_address,
                "password": hashed_password,
                "phone_number": phone_number,
                "location": location
            }

            result = db_connection.Authenticate.insert_one(user_data)

            return result.inserted_id is not None

        except Exception as e:
            print("Signup error: {}".format(e))
            return False

    @staticmethod
    def doLogin(username, password):

        db_connection = Database.getDBConnection()

        if db_connection is None:
            Alerting.databaseConnectionErrorMessage()
            return False

        try:

            username = username.strip()

            db_auth = {
                "$or": [
                    {"username": username},
                    {"email_address": username.lower()}
                ]
            }

            result = db_connection.Authenticate.find_one(db_auth)

            if result:

                if check_password_hash(result['password'], password):

                    User.is_logged_in = True

                    return result['username']

            return False

        except Exception as e:
            print("Login error: {}".format(e))
            return False

    @staticmethod
    def doLogout():

        User.is_logged_in = False

        return Alerting.logoutMessage()