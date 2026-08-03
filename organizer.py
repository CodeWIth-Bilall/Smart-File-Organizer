import os
import shutil

from file_types import FILE_TYPES
from utils import create_folder, generate_report


def clear_destination(destination_folder):
    """
    Delete all files and folders inside Organized_Files.
    """

    if os.path.exists(destination_folder):
        shutil.rmtree(destination_folder)

    os.makedirs(destination_folder)


def organize_files(source_folder, destination_folder, report_path):
    """
    Organize files into folders based on their extensions.
    """

    # Clear previous organized files
    clear_destination(destination_folder)

    total_files = 0
    moved_files = 0

    category_count = {
        "Images": 0,
        "Documents": 0,
        "Videos": 0,
        "Music": 0,
        "Archives": 0,
        "Others": 0
    }

    for file_name in os.listdir(source_folder):

        source_path = os.path.join(source_folder, file_name)

        if os.path.isdir(source_path):
            continue

        total_files += 1

        extension = os.path.splitext(file_name)[1].lower()

        category = "Others"

        for folder, extensions in FILE_TYPES.items():

            if extension in extensions:
                category = folder
                break

        category_folder = os.path.join(destination_folder, category)

        create_folder(category_folder)

        destination_path = os.path.join(category_folder, file_name)

        shutil.move(source_path, destination_path)

        moved_files += 1
        category_count[category] += 1

        print(f"Moved: {file_name} -> {category}")

    generate_report(
        report_path,
        total_files,
        moved_files,
        category_count
    )

    print("\nFiles organized successfully!")