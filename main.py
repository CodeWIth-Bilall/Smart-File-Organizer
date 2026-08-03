import os

from organizer import organize_files
from utils import show_report

# Project folders
SOURCE_FOLDER = "Source_Folder"
DESTINATION_FOLDER = "Organized_Files"
REPORT_FILE = "report.txt"


def show_menu():
    print("\n" + "=" * 40)
    print("      SMART FILE ORGANIZER")
    print("=" * 40)
    print("1. Organize Files")
    print("2. View Report")
    print("3. Exit")
    print("=" * 40)


def main():

    while True:

        show_menu()

        choice = input("Enter your choice (1-3): ")

        if choice == "1":

            if not os.path.exists(SOURCE_FOLDER):
                print(f"\n'{SOURCE_FOLDER}' folder not found!")
                continue

            organize_files(
                SOURCE_FOLDER,
                DESTINATION_FOLDER,
                REPORT_FILE
            )

        elif choice == "2":

            show_report(REPORT_FILE)

        elif choice == "3":

            print("\nThank you for using Smart File Organizer.")
            print("Goodbye!")
            break

        else:

            print("\nInvalid choice! Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()