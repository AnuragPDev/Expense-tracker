from datetime import datetime
import pandas as pd


FILE_NAME="expenses.csv"


def add_expences(amount, category, note=""):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(date)

    print("Expense added!..")


def filter_by_category():
    

    print("Expense added!..")

def view_expences():
    

    print("Your Expense!..")

def summary_by_category():
    

    print("Expense added!..")

def summary_by_month():
    

    print("Expense added!..")



def main():
    while True:
        print("==================Daily Expense Tracker=========================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Summary by Category")
        print("4. Summary by Month")
        print("5. Filter by category")
        print("6. Exit")

        choice=(input("Enter Choice: "))

        if choice=="1":
            amount=float(input("Enter amount: "))
            note= input("Enter the note:")
            category=input("Enter the category: ")
            add_expences(amount,category,note)
        elif choice=="2":
            pass
        elif choice=="3":
            pass
        elif choice=="4":
            pass
        elif choice=="5":
            pass
        elif choice=="6":
            print("Exiting.....")

            break
        else :
            print("Invalid Choice!")

if __name__=="__main__":
    main()
