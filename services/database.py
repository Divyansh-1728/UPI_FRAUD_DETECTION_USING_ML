import pymongo

class Database:
    connection = None

    @staticmethod
    def getDBConnection():
        if Database.connection is None:
            try:
                client = pymongo.MongoClient("mongodb://localhost:27017/")
                db = client["UPI"]
                Database.connection = db
                return Database.connection

            except Exception as e:
                print("Database connection error: {}".format(e))
                return None
        else:
            return Database.connection