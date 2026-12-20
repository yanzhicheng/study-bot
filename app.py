# -*- coding: utf-8 -*-
"""手机端学习任务确认页面。

启动: python app.py
手机访问: http://<电脑IP>:5000
"""

import os

from flask import Flask, render_template_string, request, redirect, url_for, jsonify

import state_cloud as st
import schedule as sch
import config
from resources import get_resources
from intensity import get_adjusted_task
from content import get_intro
from plan_data import TOTAL_DAYS

app = Flask(__name__)
app.json.ensure_ascii = False

HTML_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>每日学习推进</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif;
    background: #f5f6f8; color: #1a1a1a; line-height: 1.65; padding: 16px; padding-bottom: 40px;
  }
  .wrap { max-width: 560px; margin: 0 auto; }
  .header { text-align: center; padding: 8px 0 16px; }
  .header h1 { font-size: 19px; font-weight: 700; color: #2c3e50; }
  .header .sub { font-size: 12px; color: #7a8699; margin-top: 3px; }
  .card { background: #fff; border-radius: 14px; padding: 16px; margin-bottom: 12px; box-shadow: 0 2px 10px rgba(0,0,0,.05); }

  .day-banner { background: linear-gradient(135deg,#4f8cff,#6a6ff5); color: #fff; }
  .day-banner .daytype { display:inline-block; background: rgba(255,255,255,.22); padding: 2px 10px; border-radius: 20px; font-size: 11px; font-weight: 700; }
  .day-banner h2 { font-size: 17px; margin: 8px 0 3px; }
  .day-banner .meta { font-size: 12px; opacity: .9; }
  .day-banner .total { margin-top: 8px; font-size: 13px; font-weight: 700; }

  .progress-top { display: flex; justify-content: space-between; font-size: 12px; color: #5a6779; margin-bottom: 7px; }
  .progress-top b { color: #2c3e50; font-size: 14px; }
  .bar { height: 8px; background: #e9edf2; border-radius: 8px; overflow: hidden; }
  .bar-in { height: 100%; background: linear-gradient(90deg,#4f8cff,#36c2a8); border-radius: 8px; }

  .tag { display: inline-block; font-size: 11px; padding: 3px 10px; border-radius: 20px; background: #eaf2ff; color: #3b73d6; font-weight: 600; margin-bottom: 8px; }
  .tag.warn { background: #fff3e6; color: #d9822b; }
  .module { font-size: 17px; font-weight: 700; color: #2c3e50; margin-bottom: 12px; }
  .section { margin-bottom: 14px; }
  .section:last-child { margin-bottom: 0; }
  .sec-title { display: flex; align-items: center; font-size: 13px; font-weight: 700; color: #2c3e50; margin-bottom: 6px; }
  .sec-title .dot { width: 8px; height: 8px; border-radius: 50%; margin-right: 8px; }
  .sec1 .dot { background: #4f8cff; } .sec2 .dot { background: #f0a13c; } .sec3 .dot { background: #36c2a8; }
  .sec-body { font-size: 15px; color: #354052; padding-left: 16px; }
  .weekly-note { font-size: 12px; color: #94a0b0; background: #f7f9fc; padding: 9px 12px; border-radius: 9px; margin-top: 12px; }

  h3.sec-head { font-size: 14px; color: #2c3e50; margin-bottom: 10px; display:flex; align-items:center; }
  h3.sec-head .ic { font-size: 16px; margin-right: 6px; }
  .slot { display: flex; gap: 10px; padding: 9px 0; border-bottom: 1px dashed #eef1f5; }
  .slot:last-child { border-bottom: none; }
  .slot .t { flex: 0 0 84px; font-size: 12px; font-weight: 700; color: #4f8cff; }
  .slot .c { flex: 1; }
  .slot .c .w { font-size: 14px; font-weight: 700; color: #2c3e50; }
  .slot .c .d { font-size: 12px; color: #7a8699; margin-top: 2px; }
  .slot .c .dur { font-size: 11px; color: #36c2a8; font-weight: 600; }
  .tip { font-size: 12px; color: #d9822b; background: #fff8ee; padding: 9px 12px; border-radius: 9px; margin-top: 10px; }

  .res-item { display: flex; align-items: center; gap: 8px; padding: 9px 11px; background: #f7f9fc; border-radius: 9px; margin-bottom: 7px; }
  .res-main { flex: 1; min-width: 0; text-decoration: none; }
  .res-name { display: block; font-size: 13px; color: #2563eb; font-weight: 600; }
  .res-url { display: block; font-size: 11px; color: #a0aab8; font-weight: 400; margin-top: 2px; word-break: break-all; }
  .res-copy { flex: 0 0 auto; padding: 6px 10px; border: 1px solid #dfe5ec; background: #fff; border-radius: 7px; font-size: 12px; color: #5a6779; cursor: pointer; font-family: inherit; }
  .res-copy:active { background: #eaf2ff; }

  .btns { display: flex; gap: 10px; margin-top: 4px; }
  .btn { flex: 1; padding: 14px; border: none; border-radius: 12px; font-size: 15px; font-weight: 700; cursor: pointer; font-family: inherit; }
  .btn-done { background: linear-gradient(135deg,#36c2a8,#2aa98f); color: #fff; }
  .btn-later { background: #fff; color: #7a8699; border: 1px solid #dfe5ec; }
  .btn:active { opacity: .8; }
  .done-banner { background: #e6f7f0; color: #1f9d6b; padding: 16px; border-radius: 14px; text-align: center; font-weight: 700; font-size: 16px; margin-bottom: 12px; }
  .postpone-box textarea { width: 100%; border: 1px solid #dfe5ec; border-radius: 9px; padding: 10px; font-size: 14px; font-family: inherit; resize: vertical; min-height: 56px; }
  .postpone-box .btn { margin-top: 8px; background: #f7f9fc; color: #5a6779; border: 1px solid #dfe5ec; }
  .links { text-align: center; font-size: 13px; margin-top: 16px; }
  .links a { color: #4f8cff; text-decoration: none; margin: 0 10px; }
</style>
</head>
<body>
<div class="wrap">
  <div class="header">
    <h1>📚 每日学习推进</h1>
    <div class="sub">2026/12/20 → 2027/11/06 · 46 周计划</div>
  </div>

  <div class="card day-banner">
    <span class="daytype">{{ '休息日' if weekend else '工作日' }}</span>
    <h2>{{ date_name }}</h2>
    <div class="meta">第 {{ week }} 周 · {{ week_date }} · 第 {{ day }} 天 / {{ total }}</div>
    <div class="total">🎯 今日主目标：{{ main_goal }}</div>
    <div class="meta" style="margin-top:4px;">⏱ 今日投入：{{ total_time }}</div>
  </div>

  <div class="card">
    <div class="progress-top"><span>总进度 <b>{{ day }}</b> / {{ total }}</span><span>{{ percent }}%</span></div>
    <div class="bar"><div class="bar-in" style="width:{{ percent }}%"></div></div>
  </div>

  {% if confirmed_today %}
  <div class="done-banner">✅ 今日任务已确认完成<br><span style="font-size:13px;font-weight:400">明天将推送下一天任务</span></div>
  {% else %}

  <div class="card">
    <h3 class="sec-head"><span class="ic">🕐</span>今天的时间安排</h3>
    {% for slot in slots %}
    <div class="slot">
      <div class="t">{{ slot.time }}</div>
      <div class="c">
        <div class="w">{{ slot.what }} <span class="dur">· {{ slot.duration }}</span></div>
        <div class="d">{{ slot.detail }}</div>
      </div>
    </div>
    {% endfor %}
    <div class="tip">💡 {{ tip }}</div>
  </div>

  <div class="card">
    <span class="tag {% if postponed_note %}warn{% endif %}">今日任务</span>
    <span class="tag" style="background:#f0eaff;color:#7c4dcc;">{{ task_type }}</span>
    {% if postponed_note %}<span class="tag warn">已顺延 {{ postponed_note }} 次</span>{% endif %}
    <div class="module">{{ module }}</div>

    <div class="section" style="background:#f7f9fc;border-radius:9px;padding:10px 12px;margin-bottom:14px;">
      <div class="sec-title" style="color:#7c4dcc;"><span class="dot" style="background:#7c4dcc;"></span>📖 内容导读</div>
      <div class="sec-body" style="white-space:pre-line;font-size:13px;color:#4a5568;">{{ intro }}</div>
    </div>

    <div class="section sec1">
      <div class="sec-title"><span class="dot"></span>今天要学习</div>
      <div class="sec-body">{{ learn }}</div>
    </div>
    <div class="section sec2">
      <div class="sec-title"><span class="dot"></span>要弄懂学会</div>
      <div class="sec-body">{{ understand }}</div>
    </div>
    <div class="section" style="background:#f0f7ff;border-radius:9px;padding:10px 12px;margin-bottom:14px;">
      <div class="sec-title" style="color:#2563eb;"><span class="dot" style="background:#2563eb;"></span>今日重点（{{ '休息日' if weekend else '工作日' }}版）</div>
      <div class="sec-body" style="font-size:14px;">{{ today_focus }}</div>
    </div>
    <div class="section sec3">
      <div class="sec-title"><span class="dot"></span>今日产出要求</div>
      <div class="sec-body">{{ today_output }}</div>
    </div>
    <div class="tip">💡 {{ depth_tip }}</div>
    <div class="weekly-note">📌 本周产出目标：{{ weekly_output }}</div>
  </div>

  <div class="card">
    <h3 class="sec-head"><span class="ic">🔗</span>推荐学习资料<span style="font-size:11px;color:#a0aab8;font-weight:400;margin-left:auto">点标题跳转 · 点复制取链接</span></h3>
    {% for name, url in resources %}
    <div class="res-item">
      <a class="res-main" href="{{ url }}" target="_blank" rel="noopener">
        <span class="res-name">{{ name }}</span>
        <span class="res-url">{{ url }}</span>
      </a>
      <button class="res-copy" onclick="copyLink('{{ url }}', this)">复制</button>
    </div>
    {% endfor %}
  </div>

  <form method="post" action="/done">
    <div class="btns"><button type="submit" class="btn btn-done">✅ 完成，推送明天</button></div>
  </form>

  <div class="card postpone-box" style="margin-top:12px">
    <form method="post" action="/postpone">
      <textarea name="reason" placeholder="今天没学完？写个原因（可选），任务会自动顺延到明天"></textarea>
      <button type="submit" class="btn">⏸ 今天未完成，顺延</button>
    </form>
  </div>
  {% endif %}

  <div class="links"><a href="/history">查看历史</a><a href="/">刷新</a></div>
</div>
<script>
function copyLink(url, btn) {
  const done = () => { const old = btn.textContent; btn.textContent = '已复制'; setTimeout(() => btn.textContent = old, 1500); };
  if (navigator.clipboard && window.isSecureContext) {
    navigator.clipboard.writeText(url).then(done).catch(() => fallbackCopy(url, done));
  } else {
    fallbackCopy(url, done);
  }
}
function fallbackCopy(url, cb) {
  const ta = document.createElement('textarea');
  ta.value = url; ta.style.position = 'fixed'; ta.style.opacity = '0';
  document.body.appendChild(ta); ta.select();
  try { document.execCommand('copy'); cb(); } catch (e) {}
  document.body.removeChild(ta);
}
</script>
</body>
</html>
"""

HISTORY_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>学习历史</title>
<style>
body{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#f5f6f8;padding:16px;color:#1a1a1a}
.wrap{max-width:560px;margin:0 auto}h1{font-size:18px;margin-bottom:14px}
.item{background:#fff;border-radius:10px;padding:12px;margin-bottom:8px;font-size:13px}
.d{color:#5a6779}.done{color:#1f9d6b;font-weight:700}.post{color:#d9822b;font-weight:700}
a{color:#4f8cff;text-decoration:none;display:inline-block;margin-top:12px}
</style></head><body><div class="wrap">
<h1>学习历史</h1>
{% for h in history %}
<div class="item">
  <span class="d">第 {{ h.day }} 天 · {{ h.date }}</span>
  {% if h.status == 'done' %}<span class="done">✅ 已完成</span>
  {% else %}<span class="post">⏸ {{ h.status }}</span>{% endif %}
  {% if h.reason %}<div style="color:#94a0b0;margin-top:4px">{{ h.reason }}</div>{% endif %}
</div>
{% else %}<div class="item">暂无记录</div>{% endfor %}
<a href="/">← 返回今日任务</a>
</div></body></html>
"""


@app.route("/")
def index():
    s, task = st.get_current_task()
    if task is None:
        return "46 周计划已全部完成！🎉"
    stats = st.get_stats()
    weekend, slots, total_time, tip = sch.get_schedule(task=task)
    date_name = sch.get_day_name()
    resources = get_resources(task)
    adjusted = get_adjusted_task(task)
    postponed_note = s.get("postponed_days", 0) if not s.get("confirmed") else 0
    return render_template_string(
        HTML_TEMPLATE,
        main_goal=task["learn"],
        day=s["current_day"], total=TOTAL_DAYS,
        task_type=adjusted["task_type_label"],
        today_focus=adjusted["today_focus"],
        today_output=adjusted["today_output"],
        depth_tip=adjusted["depth_tip"],
        percent=stats["percent"], week=task["week"],
        week_date=task["week_date"],
        date_name=date_name, weekend=weekend,
        slots=slots, total_time=total_time, tip=tip,
        module=task["module"], learn=task["learn"],
        intro=get_intro(task),
        understand=task["understand"], summary=task["summary"],
        weekly_output=task["weekly_output"], resources=resources,
        confirmed_today=s.get("confirmed", False),
        postponed_note=postponed_note,
    )


@app.route("/done", methods=["POST"])
def done():
    st.confirm_today()
    return redirect(url_for("index"))


@app.route("/postpone", methods=["POST"])
def postpone():
    reason = request.form.get("reason", "")
    st.postpone_today(reason)
    return redirect(url_for("index"))


@app.route("/history")
def history():
    s = st.load_state()
    return render_template_string(HISTORY_TEMPLATE, history=list(reversed(s["history"])))


@app.route("/health")
def health():
    """保活接口：UptimeRobot 定期访问，防止 Render 免费服务休眠。"""
    return "OK", 200


@app.route("/send")
def send():
    """定时触发接口：cron-job.org 每天访问此地址触发推送。

    需要带 token 参数：/send?token=你的SEND_TOKEN
    未配置 SEND_TOKEN 时，任何访问都可触发（本地测试用）。
    """
    token = request.args.get("token", "")
    if config.SEND_TOKEN and token != config.SEND_TOKEN:
        return "Unauthorized", 401

    from push import send_daily
    ok, msg = send_daily()
    return ("OK: " if ok else "FAIL: ") + msg, 200 if ok else 500


@app.route("/ops/test")
def ops_test():
    """运维自检接口：部署上线后验证系统是否正常。

    需要带 token：/ops/test?token=你的SEND_TOKEN
    可选参数 mail=1：额外发一封测试邮件验证发信通道。
    返回 JSON，包含存储模式、当前任务、关键配置与自检结果。
    """
    token = request.args.get("token", "")
    if config.SEND_TOKEN and token != config.SEND_TOKEN:
        return "Unauthorized", 401

    from datetime import datetime

    report = {"ok": True, "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    warnings = []

    # 1. 存储 / 当前任务（会实际读一次存储：云端即 Redis）
    try:
        state = st.load_state()
        _, task = st.get_current_task()
        report["storage"] = {
            "mode": "redis" if st._using_redis() else "local",
            "current_day": state.get("current_day"),
            "confirmed": state.get("confirmed"),
            "total_days": TOTAL_DAYS,
            "week": task["week"] if task else None,
            "module": task["module"] if task else None,
            "learn": task["learn"] if task else None,
        }
        if not st._using_redis():
            warnings.append("未检测到 Upstash 环境变量，当前为本地 JSON 存储（云端部署请检查）")
    except Exception as e:
        report["ok"] = False
        report["storage"] = {"error": str(e)}

    # 2. 关键配置
    report["config"] = {
        "enable_email": config.ENABLE_EMAIL,
        "email_provider": "resend" if config.RESEND_API_KEY else ("smtp" if config.EMAIL_PASSWORD else "none"),
        "resend_key_set": bool(config.RESEND_API_KEY),
        "smtp_password_set": bool(config.EMAIL_PASSWORD),
        "email_from": config.EMAIL_FROM,
        "email_to": config.EMAIL_TO,
        "resend_from": config.RESEND_FROM,
        "phone_url": config.PHONE_URL,
        "send_token_set": bool(config.SEND_TOKEN),
    }
    if config.ENABLE_EMAIL and not (config.RESEND_API_KEY or config.EMAIL_PASSWORD):
        report["ok"] = False
        warnings.append("邮件已开启但未配置 RESEND_API_KEY 或 EMAIL_PASSWORD")
    if not config.PHONE_URL:
        warnings.append("PHONE_URL 未配置，邮件里将不会出现确认链接")

    # 3. 可选：发一封测试邮件
    if request.args.get("mail") in ("1", "true", "yes"):
        if not config.ENABLE_EMAIL:
            report["mail_test"] = {"ok": False, "msg": "邮件推送已关闭（ENABLE_EMAIL=false）"}
            report["ok"] = False
        else:
            from mailer import send_email, build_email_html
            html = build_email_html(
                "【运维测试】每日学习推进",
                "### 运维测试\n这是一封部署自检邮件，收到说明云端发信通道正常。",
                config.PHONE_URL,
            )
            ok, msg = send_email("【运维测试】每日学习推进", html)
            report["mail_test"] = {"ok": ok, "msg": msg}
            if not ok:
                report["ok"] = False

    report["warnings"] = warnings
    return jsonify(report), 200 if report["ok"] else 500


if __name__ == "__main__":
    import socket
    port = int(os.environ.get("PORT", "5000"))
    try:
        ip = socket.gethostbyname(socket.gethostname())
    except Exception:
        ip = "127.0.0.1"
    print("=" * 50)
    print("每日学习推进系统已启动")
    print("存储模式:", "云端 Redis" if st._using_redis() else "本地 JSON")
    print(f"电脑访问: http://127.0.0.1:{port}")
    print(f"手机访问(同一WiFi): http://{ip}:{port}")
    print("=" * 50)
    app.run(host="0.0.0.0", port=port, debug=False)
