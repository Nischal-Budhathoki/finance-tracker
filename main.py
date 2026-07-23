import csv
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd

from data_entry import (
    get_amount,
    get_category,
    get_date,
    get_description,
)


class Csv:

    CSV_FILE = "finance_data.csv"

    COLUMNS = [
        "date",
        "amount",
        "category",
        "description",
    ]

    DATE_FORMAT = "%d-%m-%Y"

    @classmethod
    def initialize_csv(cls):

        try:
            pd.read_csv(cls.CSV_FILE)

        except FileNotFoundError:

            df = pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.CSV_FILE, index=False)

    @classmethod
    def add_entry(
        cls,
        date,
        amount,
        category,
        description,
    ):

        new_entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description,
        }

        with open(
            cls.CSV_FILE,
            "a",
            newline="",
        ) as csvfile:

            writer = csv.DictWriter(
                csvfile,
                fieldnames=cls.COLUMNS,
            )

            writer.writerow(new_entry)

        print("\n✅ Transaction added successfully.\n")

    @classmethod
    def get_transactions(
        cls,
        start_date,
        end_date,
    ):

        df = pd.read_csv(cls.CSV_FILE)

        if df.empty:
            print("\nNo transactions available.\n")
            return None

        df["date"] = pd.to_datetime(
            df["date"],
            format=cls.DATE_FORMAT,
        )

        start = datetime.strptime(
            start_date,
            cls.DATE_FORMAT,
        )

        end = datetime.strptime(
            end_date,
            cls.DATE_FORMAT,
        )

        filtered_df = df[
            (df["date"] >= start)
            & (df["date"] <= end)
        ]

        if filtered_df.empty:
            print("\nNo transactions found.\n")
            return None

        print("\nTransactions\n")
        print(
            filtered_df.to_string(
                index=False,
                formatters={
                    "date": lambda x: x.strftime(
                        cls.DATE_FORMAT
                    )
                },
            )
        )

        income = (
            filtered_df[
                filtered_df["category"] == "Income"
            ]["amount"]
            .sum()
        )

        expense = (
            filtered_df[
                filtered_df["category"] == "Expense"
            ]["amount"]
            .sum()
        )

        print("\nSummary")
        print("-" * 35)
        print(f"Total Income   : ${income:.2f}")
        print(f"Total Expense  : ${expense:.2f}")
        print(f"Net Savings    : ${income-expense:.2f}")

        return filtered_df


def add_transaction():

    date = get_date(
        "Enter date (dd-mm-yyyy) [Press Enter for today]: ",
        allow_default=True,
    )

    amount = get_amount()

    category = get_category()

    description = get_description()

    Csv.add_entry(
        date,
        amount,
        category,
        description,
    )


def plot_transactions(df):

    if df is None:
        return

    df = df.copy()

    df["date"] = pd.to_datetime(df["date"])

    df.set_index("date", inplace=True)

    income = (
        df[df["category"] == "Income"]
        .resample("D")["amount"]
        .sum()
    )

    expense = (
        df[df["category"] == "Expense"]
        .resample("D")["amount"]
        .sum()
    )

    plt.figure(figsize=(10, 5))

    plt.plot(
        income.index,
        income.values,
        label="Income",
        linewidth=2,
    )

    plt.plot(
        expense.index,
        expense.values,
        label="Expense",
        linewidth=2,
    )

    plt.title("Income vs Expense")

    plt.xlabel("Date")

    plt.ylabel("Amount")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.show()


def menu():

    print("\n========== Finance Tracker ==========\n")

    print("1. Add Transaction")

    print("2. View Transactions")

    print("3. Exit")


def main():

    Csv.initialize_csv()

    while True:

        menu()

        choice = input("\nEnter choice: ")

        if choice == "1":

            add_transaction()

        elif choice == "2":

            start = get_date(
                "Start Date (dd-mm-yyyy): "
            )

            end = get_date(
                "End Date (dd-mm-yyyy): "
            )

            df = Csv.get_transactions(
                start,
                end,
            )

            if df is not None:

                choice = input(
                    "\nShow graph? (y/n): "
                ).lower()

                if choice == "y":
                    plot_transactions(df)

        elif choice == "3":

            print("\nThank you for using Finance Tracker.")

            break

        else:

            print("\nInvalid choice.\n")


if __name__ == "__main__":
    main()