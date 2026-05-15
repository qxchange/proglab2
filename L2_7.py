import os
import subprocess

def create_trackmix():
    print("--- Программа Trackmix (Задание №7) ---")
    ffmpeg_path = r"C:\ffmpeg-7.0.2-full_build\ffmpeg-7.0.2-full_build\bin\ffmpeg.exe"
    source_dir = input("Введите путь к папке с музыкой: ").strip().strip('"')
    if not os.path.isdir(source_dir):
        print(f"Ошибка: Папка '{source_dir}' не найдена.")
        return
    count = 5 
    frame = 10
    enable_log = True
    extended_fade = True
    dest_file = os.path.join(source_dir, "mix.mp3")

    # список файлов
    try:
        all_files = [f for f in os.listdir(source_dir) if f.lower().endswith('.mp3')]
    except Exception as e:
        print(f"Ошибка чтения: {e}")
        return

    if not all_files:
        print("MP3 файлы не найдены в указанной директории.")
        return
    if count < len(all_files):
        processed_files = all_files[:count]
    else:
        processed_files = all_files

    temp_files = []

    # (нарезка фрагментов)
    for i, filename in enumerate(processed_files, 1):
        if enable_log:
            print(f"--- processing file {i}: {filename}")

        input_path = os.path.join(source_dir, filename)
        temp_output = os.path.join(source_dir, f"temp_{i}.mp3")
        cmd = [ffmpeg_path, "-y", "-ss", "10", "-t", str(frame), "-i", input_path]

        if extended_fade:
            f_val = 2
            cmd += ["-af", f"afade=t=in:st=0:d={f_val},afade=t=out:st={frame-f_val}:d={f_val}"]

        cmd += [temp_output]
        # Запуск нарезки фрагмента
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        temp_files.append(temp_output)
    # Блок склейки фрагментов в один микс
    if temp_files:
        concat_list = os.path.join(source_dir, "list.txt")
        with open(concat_list, "w", encoding='utf-8') as f:
            for temp in temp_files:
                f.write(f"file '{os.path.abspath(temp)}'\n")
        concat_cmd = [ffmpeg_path, "-y", "-f", "concat", "-safe", "0", "-i", concat_list, "-c", "copy", dest_file]
        subprocess.run(concat_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(concat_list):
            os.remove(concat_list)
        for temp in temp_files:
            if os.path.exists(temp):
                os.remove(temp)

        print(f"\n--- done! Сборка завершена.")
        print(f"Ваш микс готов здесь: {dest_file}")

if __name__ == "__main__":
    create_trackmix()