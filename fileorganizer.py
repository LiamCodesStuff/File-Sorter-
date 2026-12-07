import os
import shutil

#Put a folder path here to not be asked what folder to sort and instead have a hardcoded folder that is automatically sorted.
#Leave it empty ("") to be asked for what folder you want to sort.
FOLDER_PATH = ""

file_types = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".ico"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm", ".flv", ".wmv"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv", ".rtf"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Executable Files": [".exe", ".msi", ".bat", ".cmd"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".xml", ".java", ".cpp", ".c"],
    "MacOS and Linux Packages": [".dmg", ".pkg", ".deb", ".rpm"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2"],
    "Other": []
}


def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for folder, extensions in file_types.items():
        if ext in extensions:
            return folder
    return "Other"


def unique_path(target_folder, filename):
    name, ext = os.path.splitext(filename)
    candidate = os.path.join(target_folder, filename)
    counter = 1
    while os.path.exists(candidate):
        candidate = os.path.join(target_folder, f"{name} ({counter}){ext}")
        counter += 1
    return candidate


def clear_category_names(folder_path):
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

        if os.path.isdir(file_path) or filename.startswith("."):
            continue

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

    print(f"\nDone. Moved {moved} file(s), skipped {skipped}.")


if __name__ == "__main__":
    if FOLDER_PATH:
        folder_path = FOLDER_PATH
    else:
        folder_path = input("Enter the folder you want to organize: ")

    folder_path = os.path.expanduser(folder_path.strip().strip('"').strip("'"))

    if not os.path.isdir(folder_path):
        print(f"That folder doesn't exist: {folder_path}")
    else:
        organize(folder_path)
