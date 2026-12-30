#!/usr/bin/env python3
"""
Render 启动入口：从环境变量读取敏感值，渲染 config.json，然后启动 xray。
环境变量：
  XRAY_UUID    - VLESS 用户 UUID
  WS_PATH      - WebSocket 路径（默认 /ws）
  PORT         - Render 注入的监听端口（默认 10000）
只做「填模板 + 启动官方 xray」，无任何其它逻辑。
"""
import os, json, subprocess, sys

uuid = os.environ.get("XRAY_UUID", "").strip()
ws_path = os.environ.get("WS_PATH", "/ws").strip() or "/ws"
port = int(os.environ.get("PORT", "10000"))

if not uuid:
    sys.exit("[entrypoint] 缺少环境变量 XRAY_UUID，拒绝启动")

tpl = open("config.template.json", "r", encoding="utf-8").read()
cfg = (tpl.replace("__PORT__", str(port))
          .replace("__UUID__", uuid)
          .replace("__WS_PATH__", ws_path))

# 校验 JSON 合法
json.loads(cfg)
open("config.json", "w", encoding="utf-8").write(cfg)
print(f"[entrypoint] config.json 已生成: port={port} ws_path={ws_path} uuid=***")

# 启动官方 xray（前台，替换当前进程）
os.execv("/usr/local/bin/xray", ["xray", "run", "-c", "config.json"])
