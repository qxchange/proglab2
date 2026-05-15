# -*- coding: utf-8 -*-
from collections import Counter
def analyze_letter_frequency():
    file_path = input("Введите путь к текстовому файлу: ")
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read().lower()
            letters = [char for char in text if char.isalpha()]
            if not letters:
                print("В файле не найдено буквенных символов.")
                return
            total = len(letters)
            counter = Counter(letters)
            print(f"\nАнализ файла: {file_path}")
            print(f"{'Буква':<8} | {'Кол-во':<8} | {'Частота (%)'}")
            print("-" * 35)
            for char, count in counter.most_common():
                percentage = (count / total) * 100
                print(f"  {char:<6} | {count:<8} | {percentage:.2f}%")
    except FileNotFoundError:
        print("Ошибка: Файл не найден!")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    analyze_letter_frequency()