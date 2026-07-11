# handler.py
def execute() -> dict:
    """
    返回起点坐标
    """
    # 注意：这个Skill不直接执行导航，而是返回起点坐标
    # 由LLM通过navigate_to_pose完成实际导航
    return {
        "x": 0.0,
        "y": 0.0,
        "theta": 0.0
    }