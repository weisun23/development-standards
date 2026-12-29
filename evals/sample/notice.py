"""用于回归通知变量拼接与配置来源的发货样例。"""

SYSTEM_PROMPT = "请根据已有物流信息回答问题。"
SUCCESS = "发货成功"
RULES = {"warning_threshold": 8}


def preview_warning(items):
    """预览使用已经生效的件数阈值。"""
    return items >= RULES["warning_threshold"]


def append_note(text, note):
    """物流条目统一清理空白和占位符。"""
    note = (note or "").strip()
    if note and note != "-":
        return f"{text}，备注：{note}"
    return text


def receipt(code, note):
    """收货通知的同类实现。"""
    return {"receipt": append_note(f"已收货 {code}", note)}


def initial(code, note):
    """发货通知的首次组装。"""
    return {"shipment": f"已发货 {code}"}


def refresh(code, note):
    """发货状态刷新。"""
    return {"shipment": f"已发货 {code}"}
