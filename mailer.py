# -*- coding: utf-8 -*-
"""邮件推送模块：通过 QQ 邮箱 SMTP 发送每日学习任务。"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header

import config


def _send_via_resend(subject, body_html):
    """通过 Resend HTTP API 发邮件（Render 免费版封禁 SMTP 端口，云端走这里）。"""
    import requests

    try:
        resp = requests.post(
            "https://api.resend.com/emails",
            headers={
                "Authorization": f"Bearer {config.RESEND_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "from": config.RESEND_FROM,
                "to": [config.EMAIL_TO],
                "subject": subject,
                "html": body_html,
            },
            timeout=20,
        )
    except Exception as e:
        return False, f"邮件发送失败: {e}"

    if resp.status_code in (200, 201):
        return True, "邮件发送成功（Resend）"
    return False, f"Resend 发送失败: {resp.status_code} {resp.text[:200]}"


def send_email(subject, body_html):
    """发送 HTML 邮件。返回 (成功与否, 消息)。

    优先用 Resend HTTP API（云端 Render 免费版无法访问 SMTP 端口）；
    未配置 RESEND_API_KEY 时回退到 QQ 邮箱 SMTP（本地开发用）。
    """
    if not config.ENABLE_EMAIL:
        return False, "邮件推送已关闭（ENABLE_EMAIL=False）"

    if config.RESEND_API_KEY:
        return _send_via_resend(subject, body_html)

    if not config.EMAIL_PASSWORD:
        return False, "未配置邮箱授权码（EMAIL_PASSWORD）"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = Header(subject, "utf-8")
    msg["From"] = config.EMAIL_FROM
    msg["To"] = config.EMAIL_TO

    # 纯文本兜底 + HTML 正文
    import re
    text = re.sub(r"<[^>]+>", "", body_html)
    msg.attach(MIMEText(text, "plain", "utf-8"))
    msg.attach(MIMEText(body_html, "html", "utf-8"))

    try:
        with smtplib.SMTP_SSL(config.SMTP_HOST, config.SMTP_PORT, timeout=20) as server:
            server.login(config.EMAIL_FROM, config.EMAIL_PASSWORD)
            server.sendmail(config.EMAIL_FROM, [config.EMAIL_TO], msg.as_string())
        return True, "邮件发送成功"
    except smtplib.SMTPAuthenticationError:
        return False, "授权码错误，请检查 EMAIL_PASSWORD（不是 QQ 登录密码）"
    except Exception as e:
        return False, f"邮件发送失败: {e}"


def build_email_html(title, markdown_body, confirm_url=""):
    """把 Markdown 风格的任务内容转成适合邮件的 HTML。

    - `[名称](url)` → 可点击超链接（蓝色按钮样式），下方附纯文本 URL 方便复制
    - `**加粗**` → 加粗标题
    """
    import html
    import re

    # 匹配 markdown 链接 [text](url)
    link_pattern = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

    def _links(text):
        """处理单行内的 [名称](url) 链接，其余转义。"""
        result = []
        pos = 0
        for m in link_pattern.finditer(text):
            before = text[pos:m.start()]
            if before:
                result.append(html.escape(before))
            label = html.escape(m.group(1))
            url = html.escape(m.group(2), quote=True)
            # 可点击的超链接 + 可复制的纯文本 URL
            result.append(
                f"<a href='{url}' style='color:#2563eb;text-decoration:none;font-weight:600;'>{label}</a>"
                f"<div style='font-size:11px;color:#94a0b0;word-break:break-all;margin:2px 0 6px;'>{url}</div>"
            )
            pos = m.end()
        rest = text[pos:]
        if rest:
            result.append(html.escape(rest))
        return "".join(result)

    def inline_format(text):
        """处理单行内的链接和行内加粗（**xx** → <strong>）。"""
        parts = re.split(r"\*\*(.+?)\*\*", text)
        result = []
        for i, part in enumerate(parts):
            if not part:
                continue
            if i % 2 == 1:
                result.append(f"<strong>{_links(part)}</strong>")
            else:
                result.append(_links(part))
        return "".join(result)

    lines = markdown_body.split("\n")
    html_parts = []
    for line in lines:
        if line.startswith("### "):
            html_parts.append(f"<h3 style='color:#2c3e50;margin:18px 0 8px;'>{html.escape(line[4:])}</h3>")
        elif line.startswith("## "):
            html_parts.append(f"<h2 style='color:#2c3e50;margin:20px 0 8px;'>{html.escape(line[3:])}</h2>")
        elif line.startswith("> "):
            html_parts.append(f"<blockquote style='background:#f7f9fc;border-left:3px solid #4f8cff;padding:8px 12px;margin:8px 0;color:#5a6779;'>{inline_format(line[2:])}</blockquote>")
        elif line.startswith("- "):
            html_parts.append(f"<div style='margin:6px 0;'>• {inline_format(line[2:])}</div>")
        elif line.startswith("**") and line.endswith("**"):
            html_parts.append(f"<p style='font-weight:700;color:#2c3e50;margin:8px 0;'>{inline_format(line[2:-2])}</p>")
        elif line == "---":
            html_parts.append("<hr style='border:none;border-top:1px solid #e9edf2;margin:14px 0;'>")
        elif line.strip() == "":
            html_parts.append("<div style='height:6px;'></div>")
        else:
            html_parts.append(f"<div style='margin:3px 0;'>{inline_format(line)}</div>")

    content = "\n".join(html_parts)

    # 确认按钮
    button_html = ""
    if confirm_url:
        button_html = f"""
        <div style='text-align:center;margin:24px 0;'>
          <a href='{html.escape(confirm_url)}' style='display:inline-block;padding:14px 32px;background:linear-gradient(135deg,#36c2a8,#2aa98f);color:#fff;text-decoration:none;border-radius:10px;font-size:16px;font-weight:700;'>👉 打开今日任务页面（确认完成 / 顺延）</a>
        </div>
        """

    return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"></head>
<body style='font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;max-width:600px;margin:0 auto;padding:16px;color:#1a1a1a;line-height:1.7;background:#f5f6f8;'>
  <div style='background:#fff;border-radius:14px;padding:20px;box-shadow:0 2px 10px rgba(0,0,0,.05);'>
    <h1 style='font-size:20px;color:#2c3e50;margin:0 0 4px;'>📚 每日学习推进</h1>
    <div style='font-size:13px;color:#7a8699;margin-bottom:16px;'>2026/12/20 → 2027/11/06 · 46 周计划</div>
    {content}
    {button_html}
    <div style='font-size:12px;color:#a0aab8;margin-top:20px;text-align:center;border-top:1px solid #eef1f5;padding-top:12px;'>
      学完点「完成」推明天 · 没学完点「顺延」自动留到明天
    </div>
  </div>
</body></html>"""


if __name__ == "__main__":
    html = build_email_html(
        "测试邮件",
        "### 测试\n**① 学习**：softmax 定义\n- 资料链接\n> 提示信息",
        "http://example.com",
    )
    print("邮件 HTML 生成成功，长度:", len(html))
