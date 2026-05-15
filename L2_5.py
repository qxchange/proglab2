# -*- coding: utf-8 -*-
import re
def find_special_words():
    user_input = input("Введите текст для анализа: ")
    pattern = r'\b[A-Z][a-zA-Z]*(\d{2}|\d{4})\b'
    results = [match.group() for match in re.finditer(pattern, user_input)]
    if results:
        print("\nНайденные слова:")
        for word in results:
            print(f"- {word}")
    else:
        print("\nСлова, соответствующие условию, не найдены.")

if __name__ == "__main__":
    find_special_words()
