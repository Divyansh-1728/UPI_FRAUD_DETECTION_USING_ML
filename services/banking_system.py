class Bank:

    @staticmethod
    def bankDetails():
        from services.operation import Operation

        try:
            Operation.addBankDetailsOperation()

        except Exception as e:
            print("Unable to add bank details: {}".format(e))