import re


def is_palindrome(s):
    # Приводим к нижнему регистру и удаляем небуквенные символы
    cleaned = re.sub(r'[^a-zа-яё0-9]', '', s.lower())
    # Сравниваем строку с её перевёрнутой версией
    return cleaned == cleaned[::-1]


# Примеры использования:
print(is_palindrome("А роза упала на лапу Азора"))  # True
print(is_palindrome("Hello"))                       # False


