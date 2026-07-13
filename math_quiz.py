#!/usr/bin/env python3
"""1分钟数学运算挑战 - 控制台命令行版"""

import random
import time
import threading
import queue


def generate_problem():
    """生成一道100以内整数的加减乘除及乘方运算题目。"""
    ops = ['+', '-', '*', '/', '**']
    op = random.choice(ops)

    if op == '+':
        a = random.randint(0, 100)
        b = random.randint(0, 100)
        answer = a + b

    elif op == '-':
        a = random.randint(0, 100)
        b = random.randint(0, 100)
        if a < b:
            a, b = b, a  # 确保结果非负
        answer = a - b

    elif op == '*':
        # 限制在20以内，避免乘积过大
        a = random.randint(0, 20)
        b = random.randint(0, 20)
        answer = a * b

    elif op == '**':
        # 限制底数和指数，避免结果过大
        a = random.randint(2, 9)
        b = random.randint(2, 3)
        answer = a ** b

    else:  # '/'
        # 确保除数不为0且能除尽
        b = random.randint(1, 100)
        # quotient 范围：1 到 100//b
        max_quotient = 100 // b
        if max_quotient < 1:
            max_quotient = 1
        quotient = random.randint(1, max_quotient)
        a = b * quotient
        answer = quotient

    return a, op, b, answer


def input_with_timeout(prompt, timeout):
    """在指定超时时间内获取用户输入，超时返回 None。"""
    q = queue.Queue()

    def _get_input():
        try:
            result = input(prompt)
            q.put(result)
        except EOFError:
            q.put('')

    t = threading.Thread(target=_get_input, daemon=True)
    t.start()

    try:
        return q.get(timeout=timeout)
    except queue.Empty:
        return None


def format_remaining(seconds):
    """将剩余秒数格式化为 mm:ss 字符串。"""
    m = int(seconds) // 60
    s = int(seconds) % 60
    return f"{m:02d}:{s:02d}"


def choose_total_time():
    """让玩家选择游戏时长，返回秒数。"""
    options = {
        '1': 60,
        '2': 120,
        '3': 180,
    }

    print("请选择游戏时长：")
    print("  1. 60 秒")
    print("  2. 120 秒")
    print("  3. 180 秒")
    print("  4. 自定义")

    while True:
        choice = input("请输入选项 (1/2/3/4): ").strip()

        if choice in options:
            return options[choice]

        if choice == '4':
            custom = input("请输入自定义时长（秒）: ").strip()
            try:
                seconds = int(custom)
            except ValueError:
                print("❌ 请输入有效的整数秒数。")
                continue

            if seconds <= 0:
                print("❌ 时长必须大于 0 秒。")
                continue

            return seconds

        print("❌ 无效选项，请重新输入。")


def main():
    print("=" * 50)
    print("         🧮 数学运算挑战 🧮")
    print("=" * 50)
    print("规则：在限定时间内尽可能多地答对题目。")
    print("      每题输入答案后按 Enter 确认。")
    print("=" * 50)

    TOTAL_TIME = choose_total_time()
    print(f"\n已选择时长：{format_remaining(TOTAL_TIME)}，按 Enter 开始计时...")
    input()
    print()

    start_time = time.time()
    questions = []
    correct_count = 0

    while True:
        elapsed = time.time() - start_time
        remaining = TOTAL_TIME - elapsed

        if remaining <= 0:
            print("\n⏰ 时间到！")
            break

        a, op, b, correct_answer = generate_problem()
        prompt = f"[剩余 {format_remaining(remaining)}] {a} {op} {b} = "

        user_input = input_with_timeout(prompt, remaining)

        elapsed_after = time.time() - start_time
        remaining_after = TOTAL_TIME - elapsed_after

        # 超时（用户未输入）
        if user_input is None:
            print("\n⏰ 时间到！")
            break

        # 解析用户答案
        try:
            user_answer = int(user_input.strip())
            is_correct = (user_answer == correct_answer)
        except ValueError:
            user_answer = user_input.strip() if user_input.strip() else "(无输入)"
            is_correct = False

        if is_correct:
            correct_count += 1
            print("  ✅ 正确！")
        else:
            print(f"  ❌ 错误！正确答案是 {correct_answer}")

        questions.append({
            'question': f"{a} {op} {b}",
            'correct_answer': correct_answer,
            'user_answer': user_answer,
            'is_correct': is_correct,
        })

        if remaining_after <= 0:
            print("\n⏰ 时间到！")
            break

    # ── 结果汇总 ──────────────────────────────────────
    total_count = len(questions)
    print()
    print("=" * 50)
    print("               📊 游戏结束！")
    print("=" * 50)
    print(f"  总题数  : {total_count}")
    print(f"  答对数  : {correct_count}")
    if total_count > 0:
        accuracy = correct_count / total_count * 100
        print(f"  正确率  : {accuracy:.2f}%")
    else:
        print("  正确率  : N/A（未作答任何题目）")

    # ── 题目详情 ──────────────────────────────────────
    if questions:
        print()
        print("─" * 50)
        print("  题目详情：")
        print("─" * 50)
        for i, q in enumerate(questions, 1):
            status = "✅" if q['is_correct'] else "❌"
            print(
                f"  {i:3}. {q['question']:>15} = {str(q['correct_answer']):<6}"
                f"  你的答案: {str(q['user_answer']):<6} {status}"
            )
    print("=" * 50)


if __name__ == '__main__':
    main()
