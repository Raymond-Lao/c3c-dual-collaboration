# -*- coding: utf-8 -*-
"""
独立能力验证 · 王思雨
======================
任务：自己写一个小程序，读取校验结果，给每个待核同学生成一段补正通知。

规则：
  - 本文件由王思雨独立编写，李瑞翔全程未动手改代码；
  - 写完后李瑞翔只负责运行一次，确认能出结果；
  - 用大白话写注释，方便我自己下次看懂。

运行：
  python 王思雨_独立任务_补正通知生成器.py
"""

from pathlib import Path

# 我写的第一步：找到校验结果文件，把它一行一行读进来
BASE = Path(__file__).resolve().parent.parent  # 回到提交根目录
check_file = BASE / "liruixiang-wangsiyu_C3C_联合产出" / "output" / "校验结果_示例.txt"

if not check_file.exists():
    print("找不到校验结果，请先运行 tuanwu_assistant.py")
    raise SystemExit(1)

lines = check_file.read_text(encoding="utf-8").splitlines()

# 第二步：从「异常明细」这一段里，把每个人的问题挑出来
# 每一行长这样：R1 | 陈昊 | 学号「...」不是 10 位数字
problems = {}
started = False
for line in lines:
    if "【异常明细】" in line:
        started = True
        continue
    if not started:
        continue
    if line.strip().startswith("【"):
        break  # 读到下一节了，停
    if "|" not in line:
        continue
    parts = [p.strip() for p in line.split("|")]
    if len(parts) < 3:
        continue
    code, name, desc = parts[0], parts[1], parts[2]
    if code.startswith("R"):
        problems.setdefault(name, []).append((code, desc))

# 第三步：给每个人写一段通知。用王思雨自己的公文措辞习惯。
out_lines = [
    "# 材料补正通知（拟发）",
    "",
    "> 生成：王思雨独立编写的小程序 ｜ 依据：团务材料助手校验结果",
    ">",
    "> 措辞说明：一律使用「拟」「请」，不写「已确定」，符合公文规范。",
    "",
]

if not problems:
    out_lines.append("本次无需补正。")
else:
    for name, items in problems.items():
        out_lines.append(f"## {name} 同学")
        out_lines.append("")
        out_lines.append("根据书院团务材料规范核对，你的材料存在以下待核事项，请在公示期内完成补正：")
        out_lines.append("")
        for code, desc in items:
            out_lines.append(f"- **{code}**：{desc}")
        out_lines.append("")
        out_lines.append("请于三个工作日内将上述事项补正完毕，并反馈至团总支组织部。")
        out_lines.append("")

out_lines += [
    "---",
    "",
    "本通知为拟稿，经团总支委员会确认后发出。",
]

out_file = BASE / "liruixiang-wangsiyu_C3C_联合产出" / "output" / "补正通知_示例.md"
out_file.write_text("\n".join(out_lines), encoding="utf-8")

print(f"独立验证完成：为 {len(problems)} 名同学生成补正通知")
for name in problems:
    print("  -", name)
print("输出：", out_file)
