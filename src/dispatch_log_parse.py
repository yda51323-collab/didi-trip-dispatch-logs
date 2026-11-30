# -*- coding: utf-8 -*-
"""派单链路日志解析。"""
import re

APP_NAME = "滴滴出行"
LINE = re.compile(
    r"^(?P<ts>[^ ]+) (?P<level>\w+)\s+app=(?P<app>[^ ]+) trace=(?P<trace>\w+) "
    r"order=(?P<order>\w+).*?topic=(?P<topic>[^ ]+) elapsed=(?P<elapsed>\d+) "
    r"status=(?P<status>\w+)"
)


def parse(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = LINE.match(line.strip())
            if m:
                rows.append(m.groupdict())
    return rows


def slow_routes(rows, threshold_ms=1800):
    seen = {}
    for r in rows:
        if int(r["elapsed"]) >= threshold_ms:
            seen.setdefault(r["topic"], []).append(r["order"])
    return seen


def timeout_ratio(rows):
    bad = [r for r in rows if r["status"] != "OK"]
    return (len(bad), len(rows), APP_NAME)
