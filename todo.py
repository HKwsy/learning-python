import os
import sys

TODO_FILE = "todos.txt"


def load():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def save(items):
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(items) + ("\n" if items else ""))


def main():
    if len(sys.argv) < 2:
        print("用法：python3 todo.py add 待辦事項 / list / done 編號")
        return
    cmd = sys.argv[1]
    items = load()
    if cmd == "add":
        text = " ".join(sys.argv[2:])
        items.append(text)
        save(items)
        print("已加入：", text)
    elif cmd == "list":
        if not items:
            print("暫時冇待辦事項。")
        for i, item in enumerate(items, 1):
            print(f"{i}. {item}")
    elif cmd == "done":
        index = int(sys.argv[2]) - 1
        print("已完成：", items.pop(index))
        save(items)
    else:
        print("唔識呢個指令。")


if __name__ == "__main__":
    main()
