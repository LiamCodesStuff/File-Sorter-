# File-Sorter
A simple Python script that sorts files in a folder (like Downloads) into categories such as Images, Documents, Videos, Music, and more based on their file extensions. Works on Windows, Linux, and macOS. Just provide the folder and it will sort out your files.

# Dependencies
This script only uses Python’s standard library (`os` and `shutil`).
Requires Python 3.6 or newer.

# How to Use

1. Download or clone this repository
2. Run `fileorganizer.py` (for example `python fileorganizer.py`)
3. Type or paste the path of the folder you want to organize and enter
4. Your folder will now be organized and files will be sorted based off their file type

# Using a hardcoded path (optional)
If you always sort the same folder and don't want to be asked every time, open `fileorganizer.py` and set `FOLDER_PATH` near the top:

```python
FOLDER_PATH = "~/Downloads"                  # Linux / macOS
FOLDER_PATH = r"C:\Users\You\Downloads"      # Windows
```

Leave it as `FOLDER_PATH = ""` to be asked for the folder instead.

# How it sorts
- Files go into a folder for their category (Images, Music, Documents, ...)
- Files with an unknown or no extension go into `Other` 
- Duplicate files are not overwritten and instead make another duplicate +1. `file.txt` `file.txt(1)` 
- Folders and hidden files are left alone

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
