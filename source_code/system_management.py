import os


def get_files():
    raw_files_list = os.listdir()
    files_list = []

    for file in raw_files_list:
        if os.path.isfile(file) and file.endswith(".mp3"):
            files_list.append(file)

    return files_list
