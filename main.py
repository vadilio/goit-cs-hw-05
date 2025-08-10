import asyncio
import aiofiles
import shutil
import argparse
import logging
from pathlib import Path
from aiofiles.os import makedirs
from aiofiles.os import wrap

# Асинхронна обгортка для shutil.copy2
async_copy2 = wrap(shutil.copy2)

# Налаштування логування
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Асинхронна функція копіювання файлу в папку по розширенню


async def copy_file(file_path: Path, output_dir: Path):
    try:
        ext = file_path.suffix.lower().lstrip('.') or 'no_extension'
        target_dir = output_dir / ext
        await makedirs(target_dir, exist_ok=True)
        target_path = target_dir / file_path.name
        await async_copy2(str(file_path), str(target_path))
        logging.info(f"Copied: {file_path} -> {target_path}")
    except Exception as e:
        logging.error(f"Failed to copy {file_path}: {e}")

# Асинхронна функція читання папки рекурсивно і обробки файлів


async def read_folder(source_dir: Path, output_dir: Path):
    tasks = []
    for file_path in source_dir.rglob('*'):
        if file_path.is_file():
            tasks.append(copy_file(file_path, output_dir))
    await asyncio.gather(*tasks)

# Основна функція


def main():
    parser = argparse.ArgumentParser(
        description="Асинхронне сортування файлів по розширенню.")
    parser.add_argument("source", type=str, help="Шлях до вихідної папки")
    parser.add_argument("output", type=str, help="Шлях до цільової папки")
    args = parser.parse_args()

    source_dir = Path(args.source).resolve()
    output_dir = Path(args.output).resolve()

    if not source_dir.exists() or not source_dir.is_dir():
        logging.error("Вихідна папка не існує або не є директорією.")
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    logging.info(f"Починаємо сортування з '{source_dir}' у '{output_dir}'")
    asyncio.run(read_folder(source_dir, output_dir))
    logging.info("Сортування завершено.")


if __name__ == "__main__":
    main()
