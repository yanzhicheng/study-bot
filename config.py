# -*- coding: utf-8 -*-
"""配置文件：本地直接改这里；云端用环境变量覆盖（环境变量优先级更高）。"""

import os


def env(key, default=""):
    """先读环境变量，没有则用默认值。"""
    return os.environ.get(key, default)


# ============ 邮件推送（QQ邮箱）============
EMAIL_FROM = env("EMAIL_FROM", "769209808@qq.com")
EMAIL_TO = env("EMAIL_TO", "769209808@qq.com")
EMAIL_PASSWORD = env("EMAIL_PASSWORD", "")   # 本地测试可临时填；云端用环境变量注入
SMTP_HOST = env("SMTP_HOST", "smtp.qq.com")
SMTP_PORT = int(env("SMTP_PORT", "465"))

# ============ 云端邮件发送（Resend HTTP API）============
# Render 免费版禁止 outbound SMTP（25/465/587），云端改用 Resend 的 HTTP 接口发信。
# 注册 https://resend.com 后用邮箱 769209808@qq.com 创建 API Key，填环境变量 RESEND_API_KEY。
# 用默认发件人 onboarding@resend.dev 时，只能发给注册 Resend 的同一个邮箱（正好是我们自己）。
RESEND_API_KEY = env("RESEND_API_KEY", "")
RESEND_FROM = env("RESEND_FROM", "onboarding@resend.dev")

# ============ 确认页面地址 ============
# 云端部署后填 Render 给你的地址，如 https://study-bot.onrender.com
PHONE_URL = env("PHONE_URL", "")

# ============ 推送时间（仅记录）============
PUSH_HOUR = 7
PUSH_MINUTE = 30

# ============ 推送渠道开关 ============
ENABLE_EMAIL = env("ENABLE_EMAIL", "true").lower() == "true"
ENABLE_SERVERCHAN = env("ENABLE_SERVERCHAN", "false").lower() == "true"
SERVERCHAN_SENDKEY = env("SERVERCHAN_SENDKEY", "")

# ============ 云端定时触发的安全令牌 ============
# cron-job.org 访问 /send?token=xxx 时需要带上，防止别人乱触发
# 云端部署时设置一个随机字符串作为环境变量 SEND_TOKEN
SEND_TOKEN = env("SEND_TOKEN", "")

# ============ Upstash Redis（云端状态存储，由 state_cloud.py 直接读环境变量）============
# UPSTASH_REDIS_REST_URL
# UPSTASH_REDIS_REST_TOKEN
