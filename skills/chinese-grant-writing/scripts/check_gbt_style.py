#!/usr/bin/env python3
"""Automated GB/T scientific writing & de-AI style checker for Chinese grant drafts."""

import re
import sys
from pathlib import Path

RULES = [
    ("英文千分位逗号 (GB/T 15835)", r"[0-9],[0-9]"),
    ("降低/减少使用倍数 (禁用降低X倍)", r"(降低|减少|下降|缩减)[^，。；\n]*倍"),
    ("区间与以上/以下冲突", r"[0-9%]+[–—~-][0-9%]+(以上|以下|左右)"),
    ("数值范围使用 en-dash 而非 ~ (GB/T 15834)", r"[0-9%]+–[0-9%]+"),
    ("百分数范围前项缺少 % (GB/T 15835)", r"(?<!%)\b\d+(?:\.\d+)?[~–—]\d+(?:\.\d+)?%"),
    ("数值与 SI 单位间缺少空格 (GB 3101)", r"\d+(?:\.\d+)?(?:nm|MHz|GHz|mm²|W|ms|us|KB|MB|GB|TB)(?![A-Za-z])"),
    ("顿号与并列连词并用 (GB/T 15834)", r"、(以及|和|与|及)"),
    ("单句含3个及以上分号 (GB/T 15834 疑似长句黏连)", r"[^。\n]*；[^。\n]*；[^。\n]*；"),
    ("疑似分号黏连非并列句 (GB/T 15834 请复核)", r"；(?:其中|不仅|此外|另外|进而|由此)"),
    ("括号嵌套 (GB/T 15834)", r"（[^（）\n]*[（(][^（）)\n]*[)）][^（）\n]*）"),
    ("图题含冒号 (GB/T 7713.2 建议空一字)", r"图[0-9]+[：:]"),
    ("Prompt/AI 脚手架元注释", r"对应报告|精简\s*\d+\s*点|^\s*---\s*$"),
    ("成对长破折号插叙 (AI 句式)", r"——[^—\n]+——"),
    ("演讲体反转/三连拔高句式 (疑似 AI 句式)", r"(?:并非|不是)[^。；\n]{2,25}而是|不仅[^。；\n]{2,40}(?:而且|还)[^。；\n]{2,40}更"),
    ("虚动词套壳翻译腔 (建议改为实义动词)", r"(?:进行了|开展了)[^，。；\n]{0,6}(?:深入的?|全面的?|系统的?)(?:探索|挖掘)|实现了对[^，。；\n]{2,15}的有效(?:捕捉|刻画|挖掘)"),
    ("疑似 AI/公关/发语词/夸大高频词", r"持续攀升|底座|赋能|跃升|落地于|释放[^，。；\n]{0,10}潜力|无缝切换|一键生成|全栈|卓越|广泛呈现|天然蕴含|陷入两难|同步栅栏|内存栅栏|规约加法树|综合降维|降维打击|签核|光晕|\bSOTA\b|值得注意的是|需要指出的是|显而易见|毋庸置疑|毫无疑问|归根结底|总而言之|痛点|抓手|闭环|顶层设计|破局|重塑|颠覆性|划时代|里程碑式|前所未有|独一无二|完美解决|奠定坚实基础|一把双刃剑|举足轻重"),
    ("中文正文疑似斜杠堆砌 (请人工核查)", r"[\u4e00-\u9fff]/[\u4e00-\u9fff]"),
    ("疑似论文自拟概念的多余英文短语括注 (不含缩写，请复核)", r"[\u4e00-\u9fff]（[A-Za-z][A-Za-z0-9-]*(?:\s+[A-Za-z][A-Za-z0-9-]*)+）"),
    ("机械重复套话", r"实验结果表明，"),
]


def check_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    total_hits = 0

    print(f"=== 中文基金文档国标与文风自检：{path} ===\n")
    for name, pattern in RULES:
        hits = []
        for idx, line in enumerate(lines, 1):
            for match in re.finditer(pattern, line):
                hits.append(f"L{idx}: {match.group(0)!r}")
        if hits:
            total_hits += len(hits)
            print(f"[!] {name} ({len(hits)} 处):")
            for h in hits:
                print(f"    - {h}")
        else:
            print(f"[OK] {name}")

    # 跨段落结构雷同检测：过多段落均使用“首先……其次……最后……”
    triad_lines = [
        f"L{idx}" for idx, line in enumerate(lines, 1)
        if re.search(r"首先.*其次.*最后", line)
    ]
    if len(triad_lines) >= 4:
        total_hits += 1
        print(f"[!] 疑似多段机械复用“首先…其次…最后…”模板 ({len(triad_lines)} 段: {', '.join(triad_lines)})")
    else:
        print("[OK] 段落起承转合多样性 (无过度复读“首先…其次…最后…”)")

    print(f"\n汇总：共检出 {total_hits} 处待复核项。")
    return 1 if total_hits > 0 else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"用法: python3 {sys.argv[0]} <markdown_file>")
        sys.exit(2)
    target = Path(sys.argv[1])
    if not target.is_file():
        print(f"错误：找不到文件 {target}")
        sys.exit(2)
    sys.exit(check_file(target))
