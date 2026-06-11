import os
from pathlib import Path

def aggregate_context():
    # Папки и файлы, которые мы прячем от нейросети
    ignore_dirs = {
        'venv', '.venv', '__pycache__', '.git', '.vscode',
        'node_modules', '.nuxt', '.output', 'dist', 'tests'
    }

    ignore_files = {
        '.DS_Store', 'project_context.txt', 'dump_project.py',
        'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml'
    }

    allowed_extensions = {
        '.py', '.txt', '.env', '.json', '.ini', '.cfg',
        '.md', '.js', '.ts', '.vue'
    }

    # Основной проект
    root_dir = Path.cwd()

    # Дополнительные директории для сканирования
    scan_dirs = [
        root_dir,
        Path("/Users/markvrks/programming/pravo_web/frontend")
    ]

    output_file = root_dir / "project_context.txt"

    print("[*] Сборка архитектуры запущена")

    count = 0

    with open(output_file, "w", encoding="utf-8") as out:

        for scan_root in scan_dirs:
            print(f"\n[*] Сканируется: {scan_root}")

            for root, dirs, files in os.walk(scan_root):
                dirs[:] = [d for d in dirs if d not in ignore_dirs]

                for file in files:
                    if file in ignore_files:
                        continue

                    file_path = Path(root) / file

                    if file_path.suffix not in allowed_extensions:
                        continue

                    try:
                        rel_path = file_path.relative_to(scan_root)

                        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                            content = f.read()

                        if not content.strip():
                            content = "<ЭТОТ ФАЙЛ ПУСТОЙ>"

                        # Добавляем префикс, чтобы было понятно, откуда файл
                        out.write(f"Источник: {scan_root}\n")
                        out.write(f"Путь к файлу: {rel_path}\n")
                        out.write(content)
                        out.write("\n\n" + "=" * 80 + "\n\n")

                        count += 1
                        print(f"[+] {rel_path}")

                    except Exception as e:
                        print(f"[-] Ошибка чтения {file_path}: {e}")

    print(f"\n[✓] Успешно! {count} файлов упаковано в {output_file}")


if __name__ == "__main__":
    aggregate_context()