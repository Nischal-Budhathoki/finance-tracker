from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"

CATEGORIES = {
    "I": "Income",
    "E": "Expense",
}


def get_date(prompt, allow_default=False):
    """
    Get and validate a date from the user.
    """

    while True:

        date_str = input(prompt).strip()

        if allow_default and date_str == "":
            return datetime.today().strftime(DATE_FORMAT)

        try:
            valid_date = datetime.strptime(
                date_str,
                DATE_FORMAT,
            )

            return valid_date.strftime(DATE_FORMAT)

        except ValueError:
            print(
                "\n❌ Invalid date."
                "\nPlease use the format: dd-mm-yyyy\n"
            )


def get_amount():
    """
    Get and validate transaction amount.
    """

    while True:

        try:
            amount = float(
                input("Enter Amount: $")
            )

            if amount <= 0:
                print(
                    "Amount must be greater than zero.\n"
                )
                continue

            return amount

        except ValueError:
            print(
                "Please enter a valid number.\n"
            )


def get_category():
    """
    Get Income or Expense category.
    """

    while True:

        print("\nTransaction Type")
        print("I - Income")
        print("E - Expense")

        category = input(
            "Enter category (I/E): "
        ).strip().upper()

        if category in CATEGORIES:
            return CATEGORIES[category]

        print(
            "\nInvalid choice."
            "\nPlease enter I or E.\n"
        )


def get_description():
    """
    Get transaction description.
    """

    while True:

        description = input(
            "Enter Description: "
        ).strip()

        if description:
            return description

        print(
            "Description cannot be empty.\n"
        )