from schedule import Schedule


def display_results(results):
    if not results:
        print("No matching courses found.")
        print("Total results: 0")
        return

    print()
    print(
        f"{'Subject':<8}{'Catalog':<9}{'Section':<9}"
        f"{'Component':<11}{'Session':<9}{'Units':<7}"
        f"{'TotEnrl':<10}{'CapEnrl':<10}{'Instructor'}"
    )
    print("-" * 100)

    for item in results:
        print(item.format_row())

    print(f"\nTotal results: {len(results)}")


def main():
    schedule = Schedule()

    if not schedule.load_csv("courses.csv"):
        return

    while True:
        print("\nCOURSE SCHEDULE SYSTEM")
        print("1. Display the full schedule")
        print("2. Find a course section by full key")
        print("3. Search by any combination of key fields")
        print("4. Search by instructor surname")
        print("5. Search by key fields AND instructor surname")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                display_results(schedule.get_all_entries())

            elif choice == "2":
                subject = input("Subject: ")
                catalog = input("Catalog: ")
                section = input("Section: ")

                if not all(x.strip() for x in
                           (subject, catalog, section)):
                    print("All three fields are required.")
                    continue

                item = schedule.get_section(
                    subject, catalog, section
                )
                display_results([item] if item else [])

            elif choice == "3":
                subject = input("Subject (optional): ")
                catalog = input("Catalog (optional): ")
                section = input("Section (optional): ")

                display_results(
                    schedule.search(subject, catalog, section)
                )

            elif choice == "4":
                instructor = input("Instructor surname: ")
                display_results(
                    schedule.search(instructor=instructor)
                )

            elif choice == "5":
                subject = input("Subject (optional): ")
                catalog = input("Catalog (optional): ")
                section = input("Section (optional): ")
                instructor = input("Instructor surname: ")

                display_results(
                    schedule.search(
                        subject, catalog, section, instructor
                    )
                )

            elif choice == "0":
                print("Thank you. Goodbye!")
                break

            else:
                print("Invalid selection. Please try again.")

        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()