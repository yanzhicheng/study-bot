# -*- coding: utf-8 -*-
"""学习进度状态管理：确认完成、自动顺延、历史记录。"""

import json
import os
from datetime import datetime, date

from plan_data import get_task, TOTAL_DAYS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE_DIR, "state.json")


def _today_str():
    return date.today().isoformat()


def _now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def default_state():
    return {
        "current_day": 1,
        "confirmed": False,          # 今日任务是否已确认完成
        "confirmed_date": None,      # 最近一次确认日期
        "postponed_days": 0,         # 累计顺延天数
        "last_push_date": None,      # 最近一次推送日期
        "start_date": _today_str(),
        "history": [],               # [{"day":1, "date":"...", "status":"done|postponed"}]
        "notes": [],                 # 用户留言
    }


def load_state():
    if not os.path.exists(STATE_FILE):
        return default_state()
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    # 兼容字段缺失
    defaults = default_state()
    for k, v in defaults.items():
        if k not in data:
            data[k] = v
    return data


def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def get_current_task():
    """返回当前任务 + 状态。"""
    state = load_state()
    task = get_task(state["current_day"])
    return state, task


def confirm_today():
    """确认今日任务完成 → 推进到下一天。"""
    state = load_state()
    if state["confirmed"]:
        return state, "今天的任务已经确认过了"

    today = _today_str()
    state["history"].append({
        "day": state["current_day"],
        "date": today,
        "status": "done",
        "confirmed_at": _now_str(),
    })
    state["confirmed"] = True
    state["confirmed_date"] = today
    state["current_day"] += 1
    if state["current_day"] > TOTAL_DAYS:
        state["completed_all"] = True
        state["current_day"] = TOTAL_DAYS
    save_state(state)
    return state, "已确认完成！明天将推送下一天的任务"


def postpone_today(reason=""):
    """标记今日未完成 → 自动顺延（任务不变）。"""
    state = load_state()
    today = _today_str()
    state["postponed_days"] += 1
    state["history"].append({
        "day": state["current_day"],
        "date": today,
        "status": "postponed",
        "reason": reason,
        "at": _now_str(),
    })
    if reason:
        state["notes"].append({"date": today, "text": reason})
    save_state(state)
    return state, "已记录顺延，明天会继续推送今天的任务"


def advance_day_if_needed():
    """每日推送前调用：如果昨天未确认，保持任务不变（顺延）；如果已确认，推进一天。

    返回 (state, was_postponed)
    """
    state = load_state()
    today = _today_str()
    last_push = state.get("last_push_date")

    if last_push == today:
        # 今天已经推送过了，不重复推进
        return state, False

    if state.get("confirmed") and state.get("confirmed_date") == last_push:
        # 昨天的任务已确认 → 推进（confirm_today 已经推进过，这里兜底）
        pass

    # 如果确认日期是昨天或更早，说明已确认，任务在 confirm 时已推进
    # 这里只处理"未确认"的情况：保持任务不变，累计顺延
    if not state.get("confirmed"):
        if last_push is not None and last_push != today:
            state["postponed_days"] += 1
            state["history"].append({
                "day": state["current_day"],
                "date": last_push,
                "status": "auto_postponed",
                "at": _now_str(),
            })

    state["last_push_date"] = today
    state["confirmed"] = False  # 新的一天，等待确认
    save_state(state)
    return state, True


def reset_all():
    """重置全部进度（危险操作，仅手动调用）。"""
    state = default_state()
    save_state(state)
    return state


def get_stats():
    state = load_state()
    done = sum(1 for h in state["history"] if h["status"] == "done")
    postponed = sum(1 for h in state["history"] if h["status"] in ("postponed", "auto_postponed"))
    total = TOTAL_DAYS
    current = state["current_day"]
    return {
        "current_day": current,
        "total_days": total,
        "done_count": done,
        "postponed_count": postponed,
        "percent": round(current / total * 100, 1),
        "confirmed_today": state.get("confirmed", False),
    }


if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "show":
        s, t = get_current_task()
        print(f"当前第 {s['current_day']} 天 / 共 {TOTAL_DAYS} 天")
        print(f"模块: {t['module']}")
        print(f"学习: {t['learn']}")
        print(f"弄懂: {t['understand']}")
        print(f"总结: {t['summary']}")
        print(f"统计: {get_stats()}")
    elif cmd == "done":
        s, msg = confirm_today()
        print(msg, "-> 当前第", s["current_day"], "天")
    elif cmd == "postpone":
        reason = sys.argv[2] if len(sys.argv) > 2 else ""
        s, msg = postpone_today(reason)
        print(msg)
    elif cmd == "reset":
        reset_all()
        print("已重置")
    elif cmd == "advance":
        s, _ = advance_day_if_needed()
        print(f"已更新推送日期，当前第 {s['current_day']} 天")
