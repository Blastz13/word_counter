#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Программа для подсчета частей речи в тексте.
Подсчитывает количество прилагательных, наречий и глаголов.
"""

import re
import sys
from typing import Dict, List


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


def count_parts_of_speech(text: str, show_words: bool = False) -> Dict[str, any]:
    """
    Подсчитывает количество прилагательных, наречий и глаголов в тексте.
    Использует регулярные выражения для поиска окончаний, характерных для русского языка.
    
    Args:
        text: Текст для анализа
        show_words: Если True, возвращает также списки найденных слов
        
    Returns:
        Словарь с количеством каждой части речи и опционально списками слов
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
    
    result = {
        'прилагательные': len(adjectives),
        'наречия': len(adverbs),
        'глаголы': len(verbs)
    }
    
    if show_words:
        result['прилагательные_список'] = adjectives
        result['наречия_список'] = adverbs
        result['глаголы_список'] = verbs
    
    return result


def print_results(results: Dict[str, any], verbose: bool = False):
    """
    Выводит результаты анализа текста.
    
    Args:
        results: Словарь с результатами анализа
        verbose: Если True, выводит также списки найденных слов
    """
    print("=" * 50)
    print("Результаты анализа текста:")
    print("=" * 50)
    
    print(f"Прилагательные: {results['прилагательные']}")
    if verbose and 'прилагательные_список' in results:
        print(f"  Найдены: {', '.join(results['прилагательные_список'][:10])}")
        if len(results['прилагательные_список']) > 10:
            print(f"  ... и еще {len(results['прилагательные_список']) - 10}")
    
    print(f"Наречия: {results['наречия']}")
    if verbose and 'наречия_список' in results:
        print(f"  Найдены: {', '.join(results['наречия_список'][:10])}")
        if len(results['наречия_список']) > 10:
            print(f"  ... и еще {len(results['наречия_список']) - 10}")
    
    print(f"Глаголы: {results['глаголы']}")
    if verbose and 'глаголы_список' in results:
        print(f"  Найдены: {', '.join(results['глаголы_список'][:10])}")
        if len(results['глаголы_список']) > 10:
            print(f"  ... и еще {len(results['глаголы_список']) - 10}")
    
    print("=" * 50)
    print(f"Всего найдено: {results['прилагательные'] + results['наречия'] + results['глаголы']} слов")
    print("=" * 50)


def main():
    """
    Главная функция программы.
    """
    if len(sys.argv) < 2:
        print("Использование: python word_counter.py <путь_к_файлу> [--verbose]")
        print("Пример: python word_counter.py test_text.txt")
        print("Опции:")
        print("  --verbose, -v  Показать найденные слова")
        sys.exit(1)
    
    filename = sys.argv[1]
    verbose = '--verbose' in sys.argv or '-v' in sys.argv
    
    # Читаем текст из файла
    text = read_text_from_file(filename)
    
    # Подсчитываем части речи
    results = count_parts_of_speech(text, show_words=verbose)
    
    # Выводим результаты
    print_results(results, verbose=verbose)


if __name__ == "__main__":
    main()
