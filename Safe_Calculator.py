"""
安全计算器
==========
支持：+ - * /  四则运算（也接受 × ÷）
异常防护：除数为零 / 非数字输入 / Ctrl+C 中断
输入 quit 随时优雅退出
"""


# ── 工具 ──────────────────────────────────────────────────

def input_safe(prompt: str) -> str:
    """捕获 Ctrl+C / Ctrl+D，统一返回 'quit'"""
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print()
        return "quit"


def fmt(n: float) -> str:
    """整数显示为整数（10.0 → 10），小数保留有效位"""
    if n == int(n) and abs(n) < 1e15:
        return str(int(n))
    return f"{n:.10g}"


# ── 主循环 ────────────────────────────────────────────────

ALIAS = {"×": "*", "÷": "/", "x": "*", "X": "*"}
VALID_OPS = {"+", "-", "*", "/"}
DISPLAY_OP = {"*": "×", "/": "÷"}


def main() -> None:
    print()
    print("═" * 40)
    print("       🧮  安全计算器")
    print("═" * 40)
    print("  支持运算：+ - * /（或 × ÷）")
    print("  任意步骤输入 quit 退出")
    print("─" * 40)

    while True:
        print()

        # ── 第一个数 ──────────────────────────────────────
        raw = input_safe("  第一个数: ")
        if raw.lower() == "quit":
            break
        try:
            a = float(raw)
        except ValueError:
            print(f"  ❌  「{raw}」不是有效数字，请输入数字（如 3 或 -2.5）。")
            continue

        # ── 运算符 ────────────────────────────────────────
        raw = input_safe("  运算符（+ - * /）: ")
        if raw.lower() == "quit":
            break
        op = ALIAS.get(raw, raw)
        if op not in VALID_OPS:
            print(f"  ❌  「{raw}」不是有效运算符，请输入 + - * / 之一。")
            continue

        # ── 第二个数 ──────────────────────────────────────
        raw = input_safe("  第二个数: ")
        if raw.lower() == "quit":
            break
        try:
            b = float(raw)
        except ValueError:
            print(f"  ❌  「{raw}」不是有效数字，请输入数字（如 3 或 -2.5）。")
            continue

        # ── 除以零 ────────────────────────────────────────
        if op == "/" and b == 0:
            print("  ❌  除数不能为零！（数学规则：任何数 ÷ 0 无意义）")
            continue

        # ── 计算 & 输出 ───────────────────────────────────
        results = {"+": a + b, "-": a - b, "*": a * b, "/": a / b}
        result  = results[op]
        symbol  = DISPLAY_OP.get(op, op)

        print(f"\n  ✅  {fmt(a)} {symbol} {fmt(b)} = {fmt(result)}")
        print("─" * 40)

    print("\n  👋  感谢使用，再见！\n")


if __name__ == "__main__":
    main()