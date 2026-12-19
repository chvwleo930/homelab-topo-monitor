# Homelab Topo Monitor

[中文](#中文说明) | [English](#english)

---

## 中文说明

一个**声明式 YAML 驱动**的 Homelab 与多地区 VPS 基础设施 SVG 拓扑图生成器 + 轻量实时探活服务。

### 特性
- **单文件 YAML 驱动**：在一份 `inventory.yaml` 中同时描述家庭内网（路由器、NAS、WOL 算力机）与跨区云端 VPS 节点。
- **一键公开脱敏（`--redact`）**：内置可配置的域名/IP 脱敏规则，一套清单同时产出内部全量图与可公开分享的脱敏架构图。
- **轻量实时探活服务**：内置 `monitor_server.py`，支持 TCP、TLS 证书到期检查与 HTTP 探活，可选 `--token` URL 路径隔离（根路径严格返回 HTTP 404）。

### 快速开始

```bash
pip install pyyaml

# 1. 生成完整拓扑 SVG
python3 topo_build.py -i inventory.example.yaml -o out/topology.svg

# 2. 生成公开脱敏版 SVG
python3 topo_build.py -i inventory.example.yaml -o out/topology-redacted.svg --redact

# 3. 启动本地实时探活看板
python3 monitor_server.py -i inventory.example.yaml --port 8788
```

---

## English

A declarative, YAML-driven SVG topology generator and lightweight TCP/TLS/HTTP live probe server for homelabs and multi-VPS fleets.

### Features
- **Single YAML Inventory**: Model home LAN devices, Tailscale nodes, and cloud VPS fleets in one file.
- **Built-in Public Redaction (`--redact`)**: Generate both full internal diagrams and public-safe redacted SVGs from the same inventory.
- **Lightweight Live Monitor**: Probe TCP ports, TLS certificate expiry, and HTTP endpoints with optional token-gated URL routing.

### License
MIT License — see [LICENSE](./LICENSE).
