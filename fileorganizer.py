import os
import shutil

#Change this to the directory you want to organize 
folder_path = "/home/youruser/yourdirectory/etc"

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


for filename in os.listdir(folder_path):
    file_path= os.path.join(folder_path,filename)
    if os.path.isdir(file_path):
        continue


    ext= os.path.splitext(filename)[1].lower()
    for folder, extensions in file_types.items():
        if ext in extensions:
            target_folder= os.path.join(folder_path, folder)
            os.makedirs(target_folder,exist_ok=True)
            shutil.move(file_path, os.path.join (target_folder,filename))
            break



