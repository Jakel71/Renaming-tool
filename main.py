import os

def rename_files_in_directory(dir):
    for file in os.listdir(dir):
        print(f"Current file name: {file}")
        names = file.split("_")
        # print(f"Split names: {names}")
        # print(f"Length of names: {len(names)}")
        if(len(names) == 11):
            newName = names[6] + "__" + names[4] + "__" + names[5] + "__Lohnbuchhaltung__" + names[10].split(" ")[0] + ".pdf"
            # print(f"New file name: {newName}")
            os.rename(os.path.join(dir, file), os.path.join(dir, newName))

rename_files_in_directory(os.getcwd())