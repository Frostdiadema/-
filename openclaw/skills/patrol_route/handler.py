# handler.py
import os
import sys

# 复用 query_location 的地点查询与校验逻辑
_skill_dir = os.path.dirname(os.path.abspath(__file__))
_query_skill_dir = os.path.join(_skill_dir, "..", "query_location")
sys.path.insert(0, os.path.abspath(_query_skill_dir))

from handler import execute as query_location


def execute(waypoints: list) -> dict:
    """
    校验途经点是否都存在于 locations.yaml 中，并返回有效路径。
    无效地点会被收集到 errors 列表中，不会静默忽略。
    """
    if not waypoints:
        return {"waypoints": [], "status": "empty", "error": "途经点列表为空"}

    valid = []
    errors = []

    for name in waypoints:
        result = query_location(name)
        if "error" in result:
            errors.append({"name": name, "error": result["error"]})
        else:
            valid.append({"name": name, "pose": result})

    status = "ready" if not errors else "partial"
    response = {
        "waypoints": valid,
        "status": status,
    }
    if errors:
        response["invalid_waypoints"] = errors

    return response