# -*- coding: utf-8 -*-
"""任务强度模块：让同一任务在工作日/休息日有明显不同的深度。

核心思想：
- 工作日（约2.75h，不含通勤）：轻量——理解概念 + 一个最小产出，点到为止
- 休息日（约4.5h）：深度——完整实验 + 对比 + 详细笔记，把本周产出干完

任务本身（learn/understand）不变，但"今天具体怎么做"和"产出要求"按日期类型差异化。
"""

from datetime import date

import schedule as sch


# 每种任务类型的执行要求由 get_intensity 按任务内容动态生成，
# 不再使用固定模板，确保时间安排/重点/产出都贴合当天具体学习内容。


def get_intensity(task, d=None):
    """根据任务类型、日期及当天任务内容，返回 (今日重点, 产出要求, 深度提示)。

    文案里嵌入当天的 learn / understand / summary，工作日/休息日强度不同。
    """
    task_type = task.get("task_type", "理论")
    weekend = sch.is_weekend(d)
    learn = task.get("learn") or "今天的核心知识点"
    understand = task.get("understand") or "今天要弄懂的问题"
    output = task.get("summary") or "今天的总结产出"

    if task_type == "实验":
        if weekend:
            return (
                f"完整做「{output}」：多组参数/方案对比，把「{understand}」验证清楚",
                f"完整 notebook + 对比表格 + 结论，直接产出「{output}」",
                "周末把实验做透，这是拉开差距的地方",
            )
        return (
            f"先看懂「{learn}」的目标和示例，理清「{understand}」的思路",
            f"跑通「{output}」的最小示例（能出结果就行），记录耗时和卡点",
            "工作日先把实验跑起来，完整对比留到周末",
        )

    if task_type == "复盘":
        if weekend:
            return (
                f"系统复盘「{learn}」：重做错题，把「{understand}」补牢",
                f"完整速查表 + 自测答案 + 错题分析（落到「{output}」）",
                "周末复盘要做透，这是把知识固化下来的关键",
            )
        return (
            f"快速过一遍「{learn}」，围绕「{understand}」查漏即可",
            f"整理 3-5 条要点到速查表（完成「{output}」）",
            "工作日复盘求快，不用面面俱到",
        )

    if task_type == "机动":
        if weekend:
            return (
                f"集中补「{learn}」的欠账，或把「{understand}」深挖一层",
                f"补齐欠账 + 完成「{output}」",
                "周末用来清欠账，别让偏差累积",
            )
        return (
            f"轻量补「{learn}」里最欠的一小块",
            f"完成一个小任务即可（如「{output}」）",
            "工作日时间有限，补一点是一点",
        )

    # 默认【理论】类
    if weekend:
        return (
            f"深入钻研「{learn}」：读原理/论文/长视频，把「{understand}」彻底搞透并自己推一遍",
            f"完整笔记 + 代码验证「{output}」+ 记录 1 个疑问",
            "周末是理解原理的黄金时间，别只停留在表面",
        )
    return (
        f"快速理解「{learn}」，看懂「{understand}」即可，不深挖",
        f"写 3-5 行笔记：用自己的话解释「{learn}」+ 最小验证「{output}」",
        "工作日只求'懂了'，实验留到周末",
    )


def get_adjusted_task(task, d=None):
    """返回按日期调整后的任务（copy，不改原始数据）。

    增加字段：
    - task_type_label: 类型标签（理论/实验/复盘/机动）
    - today_focus: 今日重点
    - today_output: 今日产出要求（覆盖原 summary 的展示）
    - depth_tip: 深度提示
    - is_weekend: 是否周末
    """
    adjusted = dict(task)
    focus, output, tip = get_intensity(task, d)
    adjusted["task_type_label"] = task.get("task_type", "理论")
    adjusted["today_focus"] = focus
    adjusted["today_output"] = output
    adjusted["depth_tip"] = tip
    adjusted["is_weekend"] = sch.is_weekend(d)
    return adjusted


if __name__ == "__main__":
    from plan_data import get_task
    from datetime import timedelta
    t = get_task(1)
    print(f"任务: {t['learn']} (类型: {t['task_type']})")
    for day in [date(2026, 12, 21), date(2026, 12, 20)]:  # 周一 / 周日
        a = get_adjusted_task(t, day)
        label = "休息日" if a["is_weekend"] else "工作日"
        print(f"\n{label} {day}:")
        print(f"  重点: {a['today_focus']}")
        print(f"  产出: {a['today_output']}")
        print(f"  提示: {a['depth_tip']}")
