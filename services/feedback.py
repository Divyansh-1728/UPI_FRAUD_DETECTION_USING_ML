from services.alerting import Alerting
from services.database import Database


class Feedback:

    @staticmethod
    def getID():
        db_connection = Database.getDBConnection()

        if db_connection is not None:
            try:
                last_user = db_connection.Feedback.find_one(
                    sort=[('_id', -1)]
                )
                last_id = int(last_user['_id']) if last_user else 0
                return last_id + 1

            except Exception as e:
                print("Error getting feedback ID: {}".format(e))
                return 1

        return 1

    @staticmethod
    def feedbackMessage(message, username):
        db_connection = Database.getDBConnection()

        if db_connection is None:
            print("Database connection unavailable.")
            return

        new_id = Feedback.getID()

        feedback_data = {
            "_id": new_id,
            "username": username,
            "message": message
        }

        try:
            result = db_connection.Feedback.insert_one(feedback_data)

            if result.inserted_id:
                Alerting.feedbackSendedMessage()

        except Exception as e:
            print("Error saving feedback: {}".format(e))