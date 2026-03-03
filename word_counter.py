#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Программа для подсчета частей речи в тексте.
Подсчитывает количество прилагательных, наречий и глаголов.
"""

import re
import sys
from typing import Dict


def read_text_from_file(filename: str) -> str:
    """
    Читает текст из файла.
    
    Args:
        filename: Путь к файлу с текстом
        
    Returns:
        Содержимое файла в виде строки
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден.")
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        sys.exit(1)


def count_parts_of_speech(text: str) -> Dict[str, int]:
    """
    Подсчитывает количество прилагательных, наречий и глаголов в тексте.
    Использует регулярные выражения для поиска окончаний, характерных для русского языка.
    
    Args:
        text: Текст для анализа
        
    Returns:
        Словарь с количеством каждой части речи
    """
    # Приводим текст к нижнему регистру для анализа
    text_lower = text.lower()
    
    # Регулярные выражения для поиска частей речи
    
    # Прилагательные: окончания -ый, -ий, -ой, -ая, -яя, -ое, -ее, -ые, -ие
    # и краткие формы -ен, -на, -но, -ны
    adjective_pattern = r'\b\w+(?:ый|ий|ой|ая|яя|ое|ее|ые|ие|ен|на|но|ны)\b'
    
    # Наречия: окончания -о, -е (после согласных), -ски, -ьи
    # Исключаем короткие слова (менее 4 букв) чтобы избежать ложных срабатываний
    adverb_pattern = r'\b\w{4,}(?:о|е|ски|ьи)\b'
    
    # Глаголы: окончания -ть, -ти, -чь (инфинитив), -ет, -ит, -ат, -ят, -ут, -ют (настоящее время),
    # -л, -ла, -ло, -ли (прошедшее время), -ешь, -ишь, -ете, -ите
    verb_pattern = r'\b\w+(?:ть|ти|чь|ет|ит|ат|ят|ут|ют|ешь|ишь|ете|ите|ал|ил|ел|ял|ала|ила|ела|яла|ало|ило|ело|яло|али|или|ели|яли)\b'
    
    # Подсчет совпадений
    adjectives = re.findall(adjective_pattern, text_lower)
    adverbs = re.findall(adverb_pattern, text_lower)
    verbs = re.findall(verb_pattern, text_lower)
    
    # Удаляем дубликаты для более точного подсчета уникальных слов
    # (можно закомментировать, если нужно считать все вхождения)
    # adjectives = list(set(adjectives))
    # adverbs = list(set(adverbs))
    # verbs = list(set(verbs))
    
    return {
        'прилагательные': len(adjectives),
        'наречия': len(adverbs),
        'глаголы': len(verbs)
    }


def main():
    """
    Главная функция программы.
    """
    if len(sys.argv) < 2:
        print("Использование: python word_counter.py <путь_к_файлу>")
        print("Пример: python word_counter.py text.txt")
        sys.exit(1)
    
    filename = sys.argv[1]
    
    # Читаем текст из файла
    text = read_text_from_file(filename)
    
    # Подсчитываем части речи
    results = count_parts_of_speech(text)
    
    # Выводим результаты
    print("=" * 50)
    print("Результаты анализа текста:")
    print("=" * 50)
    for part_of_speech, count in results.items():
        print(f"{part_of_speech.capitalize()}: {count}")
    print("=" * 50)


if __name__ == "__main__":
    main()
