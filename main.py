from data_access import access_data


def main():
    print("=" * 50)
    print(" SECURE DATA ACCESS LAYER - ABAC SYSTEM")
    print("=" * 50)

    while True:
        print("\nAvailable Users:")
        print("1. Alice (Company A - Sales)")
        print("2. Bob (Company A - Finance)")
        print("3. Charlie (Company B - Analytics)")
        print("4. Exit")

        choice = input("\nSelect User (1-4): ")

        if choice == "4":
            print("Exiting ABAC System...")
            break

        users = {
            "1": "alice",
            "2": "bob",
            "3": "charlie"
        }

        if choice not in users:
            print("Invalid choice. Try again.")
            continue

        user_id = users[choice]

        print("\nAvailable Tables:")
        print("1. sales_data")
        print("2. finance_data")
        print("3. analytics_data")

        table_choice = input("\nSelect Table (1-3): ")

        tables = {
            "1": "sales_data",
            "2": "finance_data",
            "3": "analytics_data"
        }

        if table_choice not in tables:
            print("Invalid table selection.")
            continue

        table_name = tables[table_choice]

        access_data(user_id, table_name)


if __name__ == "__main__":
    main()