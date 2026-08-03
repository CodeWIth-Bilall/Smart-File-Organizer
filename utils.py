import os
from datetime import datetime


def create_folder(folder_path):
    """
    Create a folder if it does not already exist.
    """
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)


def generate_report(report_path, total_files, moved_files, category_count):
    """
    Generate a report after organizing files.
    """

    with open(report_path, "w") as report:

        report.write("=====================================\n")
        report.write("      SMART FILE ORGANIZER REPORT\n")
        report.write("=====================================\n\n")

        report.write(f"Date: {datetime.now()}\n\n")

        report.write(f"Total Files Found : {total_files}\n")
        report.write(f"Files Moved       : {moved_files}\n\n")

        report.write("Files by Category\n")
        report.write("-----------------\n")

        for category, count in category_count.items():
            report.write(f"{category}: {count}\n")

        report.write("\nReport Generated Successfully.\n")


def show_report(report_path):
    """
    Display report on the screen.
    """

    if os.path.exists(report_path):

        with open(report_path, "r") as report:
            print("\n")
            print(report.read())

    else:
        print("\nNo report found.\n")