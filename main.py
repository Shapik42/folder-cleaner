from pathlib import Path

from config import load_rules
from organizer import apply_organization, plan_organization


def main() -> None:
    rules = load_rules()
    while True:
        print("\n=== Умный сортировщик файлов (Folder Cleaner) ===")
        print("1. Предпросмотр сортировки (без перемещения файлов)")
        print("2. Выполнить сортировку в указанной папке")
        print("0. Выход")
        choice = input("\nВыберите действие: ").strip()
        if choice == "0":
            print("Выход из программы.")
            break
        if choice not in {"1", "2"}:
            print("Ошибка: введите 1, 2 или 0.")
            continue
        folder_input = input(
            "Введите путь к папке (например, C:\\Users\\PC\\Downloads): "
        ).strip()
        target_dir = Path(folder_input)
        if not target_dir.exists() or not target_dir.is_dir():
            print("Ошибка: указанная папка не найдена. Проверьте путь.")
            continue
        plan = plan_organization(folder_input, rules)
        if not plan:
            print("В этой папке нет файлов для сортировки.")
            continue
        if choice == "1":
            print(f"\nБудет перемещено файлов: {len(plan)}")
            for source, destination in plan:
                print(
                    f"  {source.name}  --->  {destination.parent.name}/{destination.name}"
                )
        elif choice == "2":
            moved_count = apply_organization(plan)
            print(f"\nГотово! Успешно отсортировано файлов: {moved_count}")


if __name__ == "__main__":
    main()
