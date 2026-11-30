# didi-trip-dispatch-logs · 派单链路运行日志

`didi-trip-dispatch-logs` 收录滴滴出行派单链路的运行日志切片，用于复盘上游超时与改派重试。

## 目录

```
logs/dispatch-20261108.log   日志切片
src/dispatch_log_parse.py    日志解析与聚合
```

## 服务标识

- `滴滴出行` —— 业务线标识。落位于日志每行的 `app=` 标签、`src/dispatch_log_parse.py` 的 `APP_NAME` 常量、本 README。

## 使用

```python
from dispatch_log_parse import parse, slow_routes

rows = parse("logs/dispatch-20261108.log")
slow_routes(rows, threshold_ms=1800)
```

## 字段说明

| 字段 | 含义 |
|---|---|
| `trace` | 链路号 |
| `order` | 订单号，`D` + 14 位 |
| `upstream` | 上游路由 |
| `topic` | 消息主题 |
| `elapsed` | 耗时毫秒 |

## 已知问题

1. 改派日志与首次派单日志共用 `order` 前缀，需靠 `attempt` 区分。
2. 上游超时在日志里表现为 `WARN` 而非 `ERROR`，告警规则易漏。

## 维护

派单平台组
