import os
import shutil

file_types = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".ico"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm", ".flv", ".wmv"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv", ".rtf"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Executable Files": [".exe", ".msi", ".bat", ".cmd"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".xml", ".java", ".cpp", ".c"],
    "Non Windows Files": [".dmg", ".pkg", ".deb", ".rpm"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2"],
    "Other": []
}


def get_category(filename):
    """Return the category folder name for a file, or "Other" if nothing matches."""
    ext = os.path.splitext(filename)[1].lower()
    for folder, extensions in file_types.items():
        if ext in extensions:
            return folder
    return "Other"


def unique_path(target_folder, filename):
    """Return a path in target_folder that doesn't exist yet.

    photo.jpg -> photo (1).jpg -> photo (2).jpg ... so nothing gets overwritten.
    """
    name, ext = os.path.splitext(filename)
    candidate = os.path.join(target_folder, filename)
    counter = 1
    while os.path.exists(candidate):
        candidate = os.path.join(target_folder, f"{name} ({counter}){ext}")
        counter += 1
    return candidate


def clear_category_names(folder_path):
    """Rename any file that has the same name as a category (like a file called "Music"),
    so the category folder can be created. The renamed file gets sorted into Other later."""
    for folder in file_types:
        path = os.path.join(folder_path, folder)
        if os.path.isfile(path):
            new_path = unique_path(folder_path, folder + " (file)")
            os.rename(path, new_path)
            print(f"Renamed file '{folder}' to '{os.path.basename(new_path)}' so the {folder} folder can be made.")


def organize(folder_path):
    moved = 0
    skipped = 0

    clear_category_names(folder_path)

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Leave folders (including the category folders) and hidden files alone
        if os.path.isdir(file_path) or filename.startswith("."):
            continue

        # Skip this script itself if it's inside the folder being sorted
        if os.path.abspath(file_path) == os.path.abspath(__file__):
            continue

        folder = get_category(filename)
        target_folder = os.path.join(folder_path, folder)

        os.makedirs(target_folder, exist_ok=True)
        destination = unique_path(target_folder, filename)

        try:
            shutil.move(file_path, destination)
        except OSError as error:
            print(f"Skipped {filename}: {error}")
            skipped += 1
            continue

        moved += 1
        print(f"{filename} -> {folder}/{os.path.basename(destination)}")

    print(f"\nDone! Moved {moved} file(s), skipped {skipped}.")


if __name__ == "__main__":
    folder_path = input("Enter the folder you want to organize: ").strip().strip('"')
    folder_path = os.path.expanduser(folder_path)

    if not os.path.isdir(folder_path):
        print(f"That folder doesn't exist: {folder_path}")
    else:
        organize(folder_path)
