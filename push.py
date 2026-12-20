# -*- coding: utf-8 -*-
"""每日推送脚本：检查状态 → 顺延处理 → 发送邮件/微信。

- 命令行直接运行: python push.py（本地测试）
- 云端被 /send 接口调用: 调用 send_daily() 函数
"""

import sys

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import requests

import config
import state_cloud as st
import schedule as sch
from resources import get_resources
from intensity import get_adjusted_task
from content import get_intro
from plan_data import TOTAL_DAYS
from mailer import send_email, build_email_html


def build_message(state, task, postponed):
    """构造推送内容（Markdown 风格文本 + 标题）。"""
    day = state["current_day"]
    week = task["week"]
    weekend, slots, total_time, tip = sch.get_schedule(task=task)
    date_name = sch.get_day_name()

    day_type = "休息日" if weekend else "工作日"
    if postponed:
        title = f"📚 [{day_type}] 第{day}天（已顺延）· {task['module'][:12]}"
    else:
        title = f"📚 [{day_type}] 第{day}天 · {task['module'][:12]}"

    lines = [
        f"### {date_name} · {day_type} · 第{week}周",
        f"🎯 今日主目标：**{task['learn']}**",
        f"⏱ 今日投入：**{total_time}**",
        "",
        "**🕐 时间安排（按学习顺序）**",
    ]
    for slot in slots:
        lines.append(f"- `{slot['time']}` **{slot['what']}**（{slot['duration']}）：{slot['detail']}")
    lines.append(f"> 💡 {tip}")
    if postponed:
        lines.append("> ⚠️ 这个任务已顺延，昨天未完成。今天补上即可，不影响整体计划。")

    adjusted = get_adjusted_task(task)

    lines += [
        "", "---",
        "### 📖 内容导读",
        get_intro(task),
        "", "---",
        f"### 今日任务：{task['module']}（{adjusted['task_type_label']}类）",
        f"**① 学习**：{task['learn']}",
        f"**② 弄懂**：{task['understand']}",
        f"**③ 今日重点（{day_type}版）**：{adjusted['today_focus']}",
        f"**④ 今日产出要求**：{adjusted['today_output']}",
        f"> 💡 {adjusted['depth_tip']}",
        f"> 本周产出：{task['weekly_output']}",
        "",
        "**🔗 学习资料**",
    ]
    for name, url in get_resources(task):
        lines.append(f"- [{name}]({url})")

    lines += ["", f"进度：{day}/{TOTAL_DAYS}（{round(day/TOTAL_DAYS*100,1)}%）"]
    if state.get("postponed_days", 0) > 0:
        lines.append(f"累计顺延：{state['postponed_days']} 次（没关系，计划会自动调整）")

    # 确认链接
    if config.PHONE_URL:
        lines.append(f"\n[👉 点这里确认完成 / 顺延]({config.PHONE_URL})")

    return title, "\n".join(lines)


def send_daily():
    """执行每日推送（供命令行和云端 /send 接口共用）。

    返回 (成功与否, 说明文本)
    """
    state, _ = st.advance_day_if_needed()
    _, task = st.get_current_task()
    if task is None:
        return True, "全部计划已完成，无需推送"

    postponed = state.get("postponed_days", 0) > 0
    title, desp = build_message(state, task, postponed)

    results = []
    if config.ENABLE_EMAIL:
        html = build_email_html(title, desp, config.PHONE_URL)
        ok, msg = send_email(title, html)
        results.append(f"邮件: {msg}")

    if config.ENABLE_SERVERCHAN and config.SERVERCHAN_SENDKEY:
        url = f"https://sctapi.ftqq.com/{config.SERVERCHAN_SENDKEY}.send"
        try:
            requests.post(url, data={"title": title, "desp": desp}, timeout=15)
            results.append("微信: 已推送")
        except Exception as e:
            results.append(f"微信: 失败 {e}")

    if not results:
        return False, "没有启用任何推送渠道"

    return True, f"第{state['current_day']}天 - " + "; ".join(results)


def main():
    print("=" * 50)
    print("每日学习推送")
    print("=" * 50)
    print("存储模式:", "云端 Redis" if st._using_redis() else "本地 JSON")

    ok, msg = send_daily()
    print(f"[{'成功' if ok else '失败'}] {msg}")


if __name__ == "__main__":
    main()
