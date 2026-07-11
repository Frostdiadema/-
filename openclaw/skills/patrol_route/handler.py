# handler.py
def execute(waypoints: list) -> dict:
    """
    返回一个地点列表，供LLM依次导航
    """
    return {
        "waypoints": waypoints,
        "status": "ready"
    }