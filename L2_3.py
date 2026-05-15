# -*- coding: utf-8 -*-
import os
def rename_music_files():
    music_dir = input("Enter path to music directory: ").strip().strip('"')
    list_file_path = input("Enter path to text list file: ").strip().strip('"')
    if not os.path.isdir(music_dir):
        print(f"Error: '{music_dir}' is NOT a directory. Please enter folder path.")
        return

    try:
        with open(list_file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        files_in_dir = os.listdir(music_dir)
        print("\nStarting renaming process...")

        for line in lines:
            line = line.strip()
            if not line or '[' not in line or '.' not in line:
                continue
            main_part = line.split('[')[0].strip()
            number, song_name = main_part.split('.', 1)
            number = number.strip()
            song_name = song_name.strip()
            for filename in files_in_dir:
                if song_name.lower() in filename.lower():
                    old_path = os.path.join(music_dir, filename)
                    extension = os.path.splitext(filename)[1] 
                    new_name = f"{number}. {song_name}{extension}"
                    new_path = os.path.join(music_dir, new_name)
                    try:
                        os.rename(old_path, new_path)
                        print(f"SUCCESS: {filename} -> {new_name}")
                    except Exception as e:
                        print(f"FAILED to rename {filename}: {e}")
                    break
        print("\nAll done!")
    except FileNotFoundError:
        print("Error: The text file with the song list was not found.") [cite: 73]
    except Exception as e:
        print(f"Unexpected error: {e}") [cite: 76]
if __name__ == "__main__":
    rename_music_files()