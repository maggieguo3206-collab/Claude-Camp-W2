"""
待办事项清单管理器
==================
支持操作：添加待办 / 完成待办 / 查看清单 / 退出
数据持久化：自动保存到 todos.json，重启后自动加载
"""

import json
import os
from datetime import datetime


# ── 文件路径 ─────────────────────────────────────────────
# 与脚本放在同一目录下
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TODO_FILE = os.path.join(BASE_DIR, "todos.json")


# ── 文件读写 ─────────────────────────────────────────────

def load_todos() -> list:
    """
    从 todos.json 加载数据。
    - 文件不存在 → 返回空列表（首次运行）
    - 文件损坏   → 提示用户，返回空列表（不崩溃）
    """
    try:
        with open(TODO_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except FileNotFoundError:
        return []          # 正常情况：第一次运行
    except json.JSONDecodeError:
        print("  ⚠  todos.json 文件格式异常，已重置为空列表。")
        return []


def save_todos(todos: list) -> None:
    """
    将数据保存到 todos.json。
    写入失败时提示，不中断程序。
    """
    try:
        with open(TODO_FILE, "w", encoding="utf-8") as f:
            json.dump(todos, f, ensure_ascii=False, indent=2)
    except OSError as e:
        print(f"  ❌  保存失败：{e}")


# ── 核心操作 ─────────────────────────────────────────────

def add_todo(todos: list) -> None:
    """添加一条新待办"""
    print_divider()
    print("  ➕  添加待办")
    print_divider()

    title = input_safe("  待办内容: ")
    if not title:
        print("  ❌  内容不能为空。")
        return

    todo = {
        "id": len(todos) + 1,
        "title": title,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "done_at": None,
    }
    todos.append(todo)
    save_todos(todos)
    print(f"  ✅  已添加：「{title}」")


def complete_todo(todos: list) -> None:
    """将指定待办标记为已完成"""
    print_divider()
    print("  ✔  完成待办")
    print_divider()

    pending = [t for t in todos if not t["done"]]
    if not pending:
        print("  ℹ  没有未完成的待办事项。")
        return

    # 展示未完成列表供选择
    print("  未完成的待办：\n")
    for t in pending:
        print(f"    [{t['id']:>2}]  {t['title']}  （{t['created_at']}）")
    print()

    raw = input_safe("  输入要完成的编号: ")
    if not raw:
        return

    # 异常处理：输入非数字
    try:
        tid = int(raw)
    except ValueError:
        print(f"  ❌  {raw!r} 不是有效编号，请输入数字。")
        return

    # 查找对应 todo
    matched = next((t for t in todos if t["id"] == tid), None)
    if matched is None:
        print(f"  ❌  编号 {tid} 不存在。")
        return
    if matched["done"]:
        print(f"  ℹ  「{matched['title']}」已经是完成状态。")
        return

    matched["done"] = True
    matched["done_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    save_todos(todos)
    print(f"  🎉  「{matched['title']}」已标记为完成！")


def view_todos(todos: list) -> None:
    """查看全部待办（未完成在前，已完成在后）"""
    print_divider()
    print(f"  📋  待办清单（共 {len(todos)} 条）")
    print_divider()

    if not todos:
        print("  ℹ  清单为空，请先添加待办。")
        return

    pending  = [t for t in todos if not t["done"]]
    finished = [t for t in todos if t["done"]]

    if pending:
        print(f"  ⏳ 未完成（{len(pending)} 条）\n")
        for t in pending:
            print(f"    [ ] #{t['id']:>2}  {t['title']}")
            print(f"          添加于 {t['created_at']}")

    if finished:
        print(f"\n  ✅ 已完成（{len(finished)} 条）\n")
        for t in finished:
            print(f"    [✔] #{t['id']:>2}  {t['title']}")
            print(f"          完成于 {t['done_at']}")

    print()


# ── 工具 ─────────────────────────────────────────────────

def input_safe(prompt: str) -> str:
    """带异常保护的输入，捕获 Ctrl+C / Ctrl+D"""
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\n  ⚠  检测到中断，已返回主菜单。")
        return ""


def print_divider(char: str = "─", width: int = 45) -> None:
    print(char * width)


# ── 主菜单 ────────────────────────────────────────────────

def show_menu(todos: list) -> None:
    pending_count = sum(1 for t in todos if not t["done"])
    print()
    print("═" * 45)
    print("        📝  待办事项清单管理器")
    print("═" * 45)
    print(f"  1  ➕  添加待办")
    print(f"  2  ✔   完成待办")
    print(f"  3  📋  查看清单")
    print(f"  0  🚪  退出")
    print("─" * 45)
    if pending_count:
        print(f"  💡 当前有 {pending_count} 条未完成事项")
    else:
        print("  🎉 所有事项已完成！")
    print("─" * 45)


def main() -> None:
    todos = load_todos()
    print(f"\n  欢迎回来！已加载 {len(todos)} 条待办记录。")

    actions = {
        "1": lambda: add_todo(todos),
        "2": lambda: complete_todo(todos),
        "3": lambda: view_todos(todos),
    }

    while True:
        show_menu(todos)
        choice = input_safe("  请输入操作编号（0-3）: ")

        if choice == "0":
            print("\n  👋  数据已保存，再见！\n")
            break
        elif choice in actions:
            actions[choice]()
        elif choice == "":
            continue
        else:
            print(f"  ⚠  无效输入 {choice!r}，请输入 0 到 3 之间的数字。")


if __name__ == "__main__":
    main()