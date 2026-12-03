class Alerting:

    @staticmethod
    def signupSuccessMessage(registered_user):
        if registered_user:
            print("-------------------")
            print("| Signup success! |")
            print("-------------------")
        else:
            print("---------------------")
            print("| Failed to signup! |")
            print("---------------------")

    @staticmethod
    def loginSuccessMessage(logged_in_user):
        if logged_in_user:
            print("----------------------------")
            print("| Login success!")
            print("| Welcome back, {}!".format(logged_in_user))
            print("----------------------------")
        else:
            print("-----------------")
            print("| Login failed! |")
            print("-----------------")

    @staticmethod
    def invalidBankName():
        print("----------------------")
        print("| Invalid bank name! |")
        print("----------------------")

    @staticmethod
    def bankDetailsAddedMessage():
        print("------------------------------------")
        print("| Bank details added successfully! |")
        print("------------------------------------")

    @staticmethod
    def upiPinGenerateSuccessMessage():
        print("-------------------------------------")
        print("| UPI Pin has setting successfully! |")
        print("-------------------------------------")

    @staticmethod
    def logoutMessage():
        print("-------------------")
        print("| Logout success! |")
        print("-------------------")

    @staticmethod
    def feedbackSendedMessage():
        print("------------------------------------")
        print("| Feedback submitted successfully! |")
        print("------------------------------------")

    @staticmethod
    def successMessage():
        print("--------------------")
        print("| Payment success! |")
        print("--------------------")

    @staticmethod
    def fraudMessage():
        print("-----------------------------------------------------------------------")
        print("| Warning! Fraud detection. Please check your credential information. |")
        print("-----------------------------------------------------------------------")

    @staticmethod
    def databaseConnectionErrorMessage():
        print("---------------------------------")
        print("| Database Connection couldn't be Established |")
        print("---------------------------------")