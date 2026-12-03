from services.feedback import Feedback


class Issues:

    @staticmethod
    def reportIssues():
        username = input("Username: ").strip()

        if not username:
            print("Username cannot be empty.")
            return

        issues_data = input(
            "Describe the issue you are facing:\nReporting...\n"
        ).strip()

        if not issues_data:
            print("Issue description cannot be empty.")
            return

        Feedback.feedbackMessage(issues_data, username)