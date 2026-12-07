#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для определения кодировки файла (CP1251 vs UTF-8)
и перекодирования в UTF-8.
"""

import sys
import argparse
from pathlib import Path


def detect_and_convert(filepath: str, force: bool = False, inplace: bool = True, no_backup: bool = False) -> str:
    """
    Определяет кодировку файла и перекодирует в UTF-8.

    Args:
        filepath: путь к файлу
        force: если True, принудительно считает файл CP1251
        inplace: если True, перезаписывает исходный файл

    Returns:
        Строка с результатом операции
    """
    path = Path(filepath)
    if not path.exists():
        return f"Ошибка: файл '{filepath}' не найден."

    raw = path.read_bytes()

    if not raw:
        return f"Файл '{filepath}' пустой."

    # 1. Проверяем, не UTF-8 ли уже
    is_utf8 = False
    try:
        text = raw.decode('utf-8')
        is_utf8 = True
    except UnicodeDecodeError:
        pass

    if is_utf8 and not force:
        return f"Файл '{filepath}' уже в кодировке UTF-8. Конвертация не требуется."

    # 2. Пробуем CP1251
    try:
        text = raw.decode('cp1251')
        source_encoding = 'cp1251'
    except UnicodeDecodeError:
        return f"Ошибка: файл '{filepath}' не удалось прочитать ни как UTF-8, ни как CP1251."

    # 3. Пишем в UTF-8
    utf8_bytes = text.encode('utf-8')

    if inplace:
        # Создаём резервную копию
        backup_path = path
        if not no_backup:
            backup_path = path.with_suffix(path.suffix + '.cp1251.bak')
        backup_path.write_bytes(raw)
        path.write_bytes(utf8_bytes)
        return (
            f"Файл '{filepath}' перекодирован из {source_encoding} в UTF-8."
            f"Резервная копия: {backup_path}"
        )
    else:
        out_path = path.with_suffix('.utf8' + path.suffix)
        out_path.write_bytes(utf8_bytes)
        return (
            f"Файл '{filepath}' перекодирован из {source_encoding} в UTF-8."
            f"Сохранено как: {out_path}"
        )


def main():
    parser = argparse.ArgumentParser(
        description='Определить CP1251 в файле и перекодировать в UTF-8'
    )
    parser.add_argument('file', help='Путь к файлу')
    parser.add_argument(
        '-f', '--force',
        action='store_true',
        help='Принудительно перекодировать, даже если файл читается как UTF-8'
    )
    parser.add_argument(
        '-n', '--no-inplace',
        action='store_true',
        help='Не перезаписывать исходный файл, создать .utf8.txt'
    )
    parser.add_argument(
        '-b', '--no-backup',
        action='store_true',
        help='Не создавать резервную копию'
    )

    args = parser.parse_args()

    result = detect_and_convert(
        args.file,
        force=args.force,
        inplace=not args.no_inplace,
        no_backup= args.no_backup
    )
    print(result)


if __name__ == '__main__':
    main()


