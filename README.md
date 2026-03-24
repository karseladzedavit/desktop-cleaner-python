# 📂 Python Desktop File Organizer

A robust Python-based automation tool designed to clean up cluttered folders (like your Downloads or Desktop) by automatically categorizing and moving files into organized subdirectories.

## 🚀 How it Works
The script scans a target directory, identifies every file, and determines its destination based on a pre-defined extension map.

1. **Path Detection:** Uses `os.path.expanduser` to dynamically locate the current Windows user's home directory.
2. **File Identification:** Filters out sub-folders to prevent recursive errors.
3. **Extension Mapping:** Matches file extensions (e.g., `.jpg`, `.pdf`) against a dictionary of categories.
4. **Auto-Directory Creation:** Uses `os.makedirs(path, exist_ok=True)` to ensure destination folders exist.
5. **The "Others" Catch-all:** Any file with an unrecognized extension is safely moved to an "Others" folder.

## ✨ Features
- [x] **Windows Optimized:** Handles Windows backslashes and pathing automatically.
- [x] **Case Insensitive:** Recognizes both `.JPG` and `.jpg`.
- [x] **Safe Organization:** Uses a "moved" flag system to ensure files are only processed once.
- [x] **Zero Dependencies:** Uses only Python built-in libraries (`os`, `shutil`).

## 🛠️ Tech Stack
- **Language:** Python 3.x  
- **Libraries:** `os`, `shutil`

## ⚙️ Setup & Usage

1. Prerequisites
Ensure you have Python installed. Check via terminal:
```bash
python --version

2. Installation
Clone this repository:

git clone https://github.com/karseladzedavit/desktop-cleaner-python.git
cd desktop-cleaner-python
 
4. Run
python main.py

🗺️ Extension Map
| Folder    | Supported Extensions                  |
| --------- | ------------------------------------- |
| Images    | .jpg, .jpeg, .png, .gif, .bmp         |
| Documents | .pdf, .docx, .txt, .xlsx, .pptx, .csv |
| Videos    | .mp4, .mov, .avi, .mkv                |
| Music     | .mp3, .wav, .flac                     |
| Archives  | .zip, .rar, .7z                       |
