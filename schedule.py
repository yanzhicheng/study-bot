# -*- coding: utf-8 -*-
"""时间段安排：根据今天是工作日还是休息日，给出不同的时间规划。"""

from datetime import date

# 工作日安排（8:30 出发，21:00 到家）
# 利用通勤（来回约 1 小时）、午休和晚上休息时间，较原来多挤出约 1 小时学习
WORKDAY_SCHEDULE = [
    {
        "time": "07:00 - 07:45",
        "duration": "45 分钟",
        "what": "理论输入",
        "detail": "读今天的学习文档 / 看视频讲解，先建立概念框架",
        "level": "轻",
    },
    {
        "time": "通勤路上（来回约 1 小时）",
        "duration": "碎片时间",
        "what": "音频复习",
        "detail": "听昨天的速查笔记录音 / 在脑子里过一遍今天要弄懂的问题，不用记笔记",
        "level": "轻",
    },
    {
        "time": "12:30 - 13:15",
        "duration": "45 分钟",
        "what": "午休巩固",
        "detail": "利用午休把上午学的内容动手试一小步，或看今天的产出示例",
        "level": "轻",
    },
    {
        "time": "21:15 - 22:15",
        "duration": "60 分钟",
        "what": "动手实践",
        "detail": "完成今天的「总结产出」：写代码 / 跑实验 / 做笔记",
        "level": "重",
    },
    {
        "time": "22:15 - 22:30",
        "duration": "15 分钟",
        "what": "睡前复盘",
        "detail": "用 3 行速查记下今天的核心点，写 1 个还没弄懂的疑问",
        "level": "轻",
    },
]
WORKDAY_TOTAL = "约 2.75 小时（不含通勤）"
WORKDAY_TIP = "工作日利用通勤/午休/睡前的小块时间积少成多；只求「理解 + 一个最小产出」，没完成就顺延，别熬夜。"

# 休息日安排
WEEKEND_SCHEDULE = [
    {
        "time": "09:00 - 11:00",
        "duration": "2 小时",
        "what": "主攻学习",
        "detail": "集中攻今天的核心知识点，看长视频 / 读论文 / 跑通示例",
        "level": "重",
    },
    {
        "time": "14:00 - 16:00",
        "duration": "2 小时",
        "what": "实验产出",
        "detail": "完成今天的「总结产出」，跑 notebook / 写代码 / 做对比实验",
        "level": "重",
    },
    {
        "time": "20:00 - 20:30",
        "duration": "30 分钟",
        "what": "复盘整理",
        "detail": "整理速查笔记，确认本周产出目标进度",
        "level": "轻",
    },
]
WEEKEND_TOTAL = "约 4.5 小时"
WEEKEND_TIP = "周末是主战场，把本周的核心产出集中完成，为工作日减负。"


def is_weekend(d=None):
    """判断今天是否周末（周六=5，周日=6）。可传入 date 对象用于测试。"""
    if d is None:
        d = date.today()
    return d.weekday() >= 5


def _task_fields(task):
    """取出当天任务的关键内容：学习 / 弄懂 / 产出。"""
    learn = task.get("learn") or "今天的核心知识点"
    understand = task.get("understand") or "今天要弄懂的问题"
    output = task.get("summary") or "今天的总结产出"
    return learn, understand, output


def get_schedule(d=None, task=None):
    """返回 (是否周末, 时间段列表, 总时长, 提示)。

    传入 task 时，时间安排贴合当天具体学习内容，按
    「学 learn → 弄懂 understand → 做 summary」的顺序展开；
    不传 task 时退回通用模板（兼容旧调用/测试）。
    """
    weekend = is_weekend(d)

    if task is None:
        if weekend:
            return True, WEEKEND_SCHEDULE, WEEKEND_TOTAL, WEEKEND_TIP
        return False, WORKDAY_SCHEDULE, WORKDAY_TOTAL, WORKDAY_TIP

    learn, understand, output = _task_fields(task)

    if weekend:
        slots = [
            {
                "time": "09:00 - 11:00",
                "duration": "2 小时",
                "what": "主攻学习",
                "detail": f"学「{learn}」，重点弄懂「{understand}」——边看边推一遍",
                "level": "重",
            },
            {
                "time": "14:00 - 16:00",
                "duration": "2 小时",
                "what": "实验产出",
                "detail": f"动手完成「{output}」，跑通后记录结果和验证过程",
                "level": "重",
            },
            {
                "time": "20:00 - 20:30",
                "duration": "30 分钟",
                "what": "复盘整理",
                "detail": f"把「{learn}」整理进速查表，记下 1 个还没弄懂的疑问",
                "level": "轻",
            },
        ]
        tip = f"今日主目标：先吃透「{learn}」，再动手做「{output}」。"
        return True, slots, WEEKEND_TOTAL, tip

    slots = [
        {
            "time": "07:00 - 07:45",
            "duration": "45 分钟",
            "what": "理论输入",
            "detail": f"读「{learn}」的文档/视频，先建立概念框架",
            "level": "轻",
        },
        {
            "time": "通勤路上（来回约 1 小时）",
            "duration": "碎片时间",
            "what": "音频复习",
            "detail": f"在脑子里过一遍「{understand}」，不用记笔记",
            "level": "轻",
        },
        {
            "time": "12:30 - 13:15",
            "duration": "45 分钟",
            "what": "午休巩固",
            "detail": f"把「{learn}」再顺一遍，动手试「{output}」的第一个小步骤",
            "level": "轻",
        },
        {
            "time": "21:15 - 22:15",
            "duration": "60 分钟",
            "what": "动手实践",
            "detail": f"完成「{output}」的最小版本（能跑就行）",
            "level": "重",
        },
        {
            "time": "22:15 - 22:30",
            "duration": "15 分钟",
            "what": "睡前复盘",
            "detail": f"用 3 行速查记下「{learn}」，写 1 个还没弄懂的疑问",
            "level": "轻",
        },
    ]
    tip = f"今日主目标：理解「{learn}」，并做出「{output}」的最小版本。"
    return False, slots, WORKDAY_TOTAL, tip


def get_day_name(d=None):
    """返回今天的中文日期，如 '12月20日 周日'。"""
    if d is None:
        d = date.today()
    weekdays = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
    return f"{d.month}月{d.day}日 {weekdays[d.weekday()]}"


if __name__ == "__main__":
    from datetime import timedelta
    for i in range(7):
        d = date(2026, 12, 20) + timedelta(days=i)
        weekend, _, total, _ = get_schedule(d)
        print(f"{get_day_name(d)}: {'休息日' if weekend else '工作日'} {total}")
