# -*- coding: utf-8 -*-
"""云端状态存储：Upstash Redis（免费层）。

通过环境变量自动切换：
- 设置了 UPSTASH_REDIS_REST_URL 和 UPSTASH_REDIS_REST_TOKEN → 用 Redis（云端）
- 否则 → 用本地 state.json（本地开发）

Upstash Redis 提供 REST API，无需额外依赖，用 requests 即可。
"""

import json
import os
from datetime import datetime, date

import requests

from plan_data import get_task, TOTAL_DAYS

STATE_KEY = "study_bot:state"

REDIS_URL = os.environ.get("UPSTASH_REDIS_REST_URL", "").rstrip("/")
REDIS_TOKEN = os.environ.get("UPSTASH_REDIS_REST_TOKEN", "")


def _using_redis():
    return bool(REDIS_URL and REDIS_TOKEN)


def _today_str():
    return date.today().isoformat()


def _now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def default_state():
    return {
        "current_day": 1,
        "confirmed": False,
        "confirmed_date": None,
        "postponed_days": 0,
        "last_push_date": None,
        "start_date": _today_str(),
        "history": [],
        "notes": [],
    }


def _redis_command(command):
    """执行 Upstash Redis REST 命令。command 是参数列表，如 ['GET', key]。"""
    resp = requests.post(
        f"{REDIS_URL}",
        json=command,
        headers={"Authorization": f"Bearer {REDIS_TOKEN}"},
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json().get("result")


def load_state():
    if _using_redis():
        raw = _redis_command(["GET", STATE_KEY])
        if not raw:
            return default_state()
        state = json.loads(raw) if isinstance(raw, str) else raw
    else:
        # 本地模式
        import state as local_state
        return local_state.load_state()

    defaults = default_state()
    for k, v in defaults.items():
        if k not in state:
            state[k] = v
    return state


def save_state(state):
    if _using_redis():
        _redis_command(["SET", STATE_KEY, json.dumps(state, ensure_ascii=False)])
    else:
        import state as local_state
        local_state.save_state(state)


def get_current_task():
    state = load_state()
    task = get_task(state["current_day"])
    return state, task


def confirm_today():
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
    """每日推送前调用：处理自动顺延。"""
    state = load_state()
    today = _today_str()
    last_push = state.get("last_push_date")

    if last_push == today:
        return state, False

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
    state["confirmed"] = False
    save_state(state)
    return state, True


def get_stats():
    state = load_state()
    done = sum(1 for h in state["history"] if h["status"] == "done")
    postponed = sum(1 for h in state["history"] if h["status"] in ("postponed", "auto_postponed"))
    current = state["current_day"]
    return {
        "current_day": current,
        "total_days": TOTAL_DAYS,
        "done_count": done,
        "postponed_count": postponed,
        "percent": round(current / TOTAL_DAYS * 100, 1),
        "confirmed_today": state.get("confirmed", False),
    }


def reset_all():
    save_state(default_state())


if __name__ == "__main__":
    print("存储模式:", "Upstash Redis（云端）" if _using_redis() else "本地 state.json")
    s, t = get_current_task()
    print(f"当前第 {s['current_day']} 天: {t['learn'] if t else '已完成'}")
