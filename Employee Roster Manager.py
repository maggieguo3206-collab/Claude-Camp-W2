"""
学院花名册管理器
================
支持操作：添加学员 / 查询学员 / 删除学员 / 查看全部 / 退出
数据结构：用字典存储，键为学号，值为 {姓名, 邮箱, 加入日期}
"""

import re
from datetime import datetime


# ── 数据存储 ──────────────────────────────────────────────
# 结构：{ 学号(str): {"name": str, "email": str, "join_date": str} }
roster: dict = {}


# ── 工具函数 ──────────────────────────────────────────────

def is_valid_email(email: str) -> bool:
    """简单验证邮箱格式"""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    return bool(re.match(pattern, email))


def is_valid_date(date_str: str) -> bool:
    """验证日期格式 YYYY-MM-DD"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def input_safe(prompt: str) -> str:
    """带异常保护的输入，捕获 Ctrl+C / Ctrl+D"""
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\n⚠  检测到中断，已返回主菜单。")
        return ""


def print_divider(char: str = "─", width: int = 45) -> None:
    print(char * width)


def print_student(student_id: str, info: dict) -> None:
    """格式化打印单条学员信息"""
    print(f"  学号  : {student_id}")
    print(f"  姓名  : {info['name']}")
    print(f"  邮箱  : {info['email']}")
    print(f"  加入  : {info['join_date']}")


# ── 核心操作 ──────────────────────────────────────────────

def add_student() -> None:
    """添加新学员"""
    print_divider()
    print("  ➕  添加学员")
    print_divider()

    # 学号
    student_id = input_safe("  请输入学号（如 S001）: ")
    if not student_id:
        return
    if student_id in roster:
        print(f"  ❌  学号 {student_id!r} 已存在，请换一个。")
        return

    # 姓名
    name = input_safe("  请输入姓名: ")
    if not name:
        print("  ❌  姓名不能为空。")
        return

    # 邮箱
    email = input_safe("  请输入邮箱: ")
    if not email:
        print("  ❌  邮箱不能为空。")
        return
    if not is_valid_email(email):
        print("  ❌  邮箱格式不正确，请使用 xxx@yyy.com 格式。")
        return

    # 加入日期
    today = datetime.today().strftime("%Y-%m-%d")
    join_date = input_safe(f"  请输入加入日期（格式 YYYY-MM-DD，直接回车默认今天 {today}）: ")
    if not join_date:
        join_date = today
    elif not is_valid_date(join_date):
        print("  ❌  日期格式不正确，请使用 YYYY-MM-DD（如 2024-09-01）。")
        return

    # 写入字典
    roster[student_id] = {
        "name": name,
        "email": email,
        "join_date": join_date,
    }
    print(f"\n  ✅  学员 {name}（{student_id}）已成功添加！")


def query_student() -> None:
    """按学号或姓名查询"""
    print_divider()
    print("  🔍  查询学员")
    print_divider()

    if not roster:
        print("  ℹ  花名册为空，请先添加学员。")
        return

    keyword = input_safe("  输入学号或姓名进行查询: ")
    if not keyword:
        return

    # 同时匹配学号和姓名（忽略大小写）
    results = {
        sid: info
        for sid, info in roster.items()
        if keyword.lower() in sid.lower() or keyword.lower() in info["name"].lower()
    }

    if not results:
        print(f"  ❌  未找到与 {keyword!r} 相关的学员。")
        return

    print(f"\n  共找到 {len(results)} 条记录：")
    for sid, info in results.items():
        print_divider("·")
        print_student(sid, info)
    print_divider("·")


def delete_student() -> None:
    """按学号删除学员"""
    print_divider()
    print("  🗑  删除学员")
    print_divider()

    if not roster:
        print("  ℹ  花名册为空，没有可删除的学员。")
        return

    student_id = input_safe("  请输入要删除的学号: ")
    if not student_id:
        return

    if student_id not in roster:
        print(f"  ❌  学号 {student_id!r} 不存在。")
        return

    info = roster[student_id]
    print(f"\n  即将删除：{info['name']}（{student_id}）")
    confirm = input_safe("  确认删除？输入 yes 确认，其他取消: ")
    if confirm.lower() == "yes":
        del roster[student_id]
        print(f"  ✅  已成功删除学员 {info['name']}。")
    else:
        print("  ↩  已取消删除。")


def list_all_students() -> None:
    """查看全部学员"""
    print_divider()
    print(f"  📋  全部学员（共 {len(roster)} 人）")
    print_divider()

    if not roster:
        print("  ℹ  花名册为空，请先添加学员。")
        return

    for sid, info in roster.items():
        print_student(sid, info)
        print_divider("·")


# ── 主菜单 ────────────────────────────────────────────────

def show_menu() -> None:
    print()
    print_divider("═")
    print("       🎓  学院花名册管理器")
    print_divider("═")
    print("  1  ➕  添加学员")
    print("  2  🔍  查询学员")
    print("  3  🗑  删除学员")
    print("  4  📋  查看全部学员")
    print("  0  🚪  退出")
    print_divider("─")


def main() -> None:
    print("\n  欢迎使用学院花名册管理器！")

    actions = {
        "1": add_student,
        "2": query_student,
        "3": delete_student,
        "4": list_all_students,
    }

    while True:
        show_menu()
        choice = input_safe("  请输入操作编号（0-4）: ")

        if choice == "0":
            print("\n  👋  感谢使用，再见！\n")
            break
        elif choice in actions:
            actions[choice]()
        elif choice == "":
            # 用户触发了中断，已在 input_safe 提示，继续循环
            continue
        else:
            print(f"  ⚠  无效输入 {choice!r}，请输入 0 到 4 之间的数字。")


# ── 入口 ──────────────────────────────────────────────────

if __name__ == "__main__":
    main()