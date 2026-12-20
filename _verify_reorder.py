# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding="utf-8")
from datetime import date, timedelta
import plan_data

weeks = plan_data.WEEKLY_PLAN
print("weeks:", len(weeks), "days:", plan_data.TOTAL_DAYS, "end:", plan_data.END_DATE)
start = date.fromisoformat(plan_data.START_DATE)
bad = []
for w in weeks:
    s = start + timedelta(days=(w["w"] - 1) * 7)
    e = s + timedelta(days=6)
    exp = f"{s.month:02d}/{s.day:02d}-{e.month:02d}/{e.day:02d}"
    if w["date"] != exp or len(w["daily"]) != 7:
        bad.append((w["w"], w["date"], exp, len(w["daily"])))
print("bad weeks:", bad or "none")
for w in weeks[22:29]:
    print(f"W{w['w']} {w['date']} | {w['module']} | 首日: {w['daily'][0][0]}")
print("--- 末尾周 ---")
for w in weeks[41:46]:
    print(f"W{w['w']} {w['date']} | {w['module']}")
# 重复/缺失模块检查
mods = [w["module"] for w in weeks]
print("module count unique check passed:", len(set(mods)) == len(mods))
