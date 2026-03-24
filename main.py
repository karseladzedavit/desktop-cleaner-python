import os
import shutil

home_dir = os.path.expanduser("~")

path = os.path.join(home_dir, "Downloads")

list_items = os.listdir(path)

extension_map = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z"]
}


for item in list_items:
    moved = False
    item_path = os.path.join(path,item)
    if(os.path.isfile(item_path)):
        ext = os.path.splitext(item)[1].lower()
        for fold_name , extensions in extension_map.items():
            if ext in extensions:
                new_path = os.path.join(path,fold_name)
                if(os.path.exists(new_path)):
                    shutil.move(item_path, new_path)
                    moved = True
                    break
                else: 
                    os.makedirs(new_path)
                    shutil.move(item_path, new_path)
                    moved = True
                    break
            
        if(not moved):    
            others_path = os.path.join(path,"Others")
            os.makedirs(others_path, exist_ok=True)  
            shutil.move(item_path, others_path)
        
                
       


