# handler.py
import os
import sys

# 将 query_location skill 目录加入 path，复用其地点查询逻辑
_skill_dir = os.path.dirname(os.path.abspath(__file__))
_query_skill_dir = os.path.join(_skill_dir, "..", "query_location")
sys.path.insert(0, os.path.abspath(_query_skill_dir))

from handler import execute as query_location


def execute() -> dict:
    """
    返回"起点"的坐标。
    坐标来源于 locations.yaml，因此与 query_location 保持一致。
    注意：此 Skill 不直接执行导航，而是返回坐标供 LLM 决策。
    """
    result = query_location("起点")
    if "error" in result:
        # 兜底：若 locations.yaml 中无"起点"，返回原点
        return {"x": 0.0, "y": 0.0, "theta": 0.0, "warning": result["error"]}
    return result