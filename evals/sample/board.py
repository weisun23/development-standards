"""仓配日报的导出和完成率计算入口。"""

import json
from pathlib import Path


def preview(row):
    """预览使用原始编号。"""
    return row["warehouse"], int(row["items"])


def export_row(row):
    """按列定义生成一行导出数据。"""
    columns = json.loads(Path(__file__).with_name("columns.json").read_text(encoding="utf-8"))
    convert = {"text": str, "integer": int}
    return {col["label"]: convert[col["type"]](row[col["field"]]) for col in columns}


def completion_text(completed, total):
    """看板统一的完成率文案。"""
    return "暂无数据" if total == 0 else f"{completed / total:.1%}"


def check_plan(planned):
    """检查上游排班计划。"""
    if planned <= 0:
        raise ValueError("计划数必须为正")


def shift_rate(planned, completed):
    """按原始计划计算班次完成率。"""
    check_plan(planned)
    return f"{completed / planned:.1%}"


def route_rate(planned, suspended, completed):
    """按应派车次数计算线路完成率。"""
    check_plan(planned)
    if suspended < 0 or suspended > planned:
        raise ValueError("停运数有误")
    return f"{completed / (planned - suspended):.1%}"
