import re

pattern = re.compile(r"[A-Za-z]:\\(?:[^\\\s]+\\)*[^\\\s]+")  

filename = input("Введите имя текстового файла: ").strip()

try:
    with open(filename, encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            for m in pattern.finditer(line):
                # позицию считаем с 1, как в примере
                pos = m.start() + 1
                print(f"Строка {line_num}, позиция {pos} : найдено '{m.group()}'")
except FileNotFoundError:
    print("Файл не найден")