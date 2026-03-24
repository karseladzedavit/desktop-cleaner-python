import os

home_dir = os.path.expanduser("~")

path = os.path.join(home_dir,"Desktop","test_downloads")

list_items = os.listdir(path)

for item in list_items:
    item_path = os.path.join(path,item)
    if(os.path.isfile(item_path)):
        print(item)

print(list_items)
