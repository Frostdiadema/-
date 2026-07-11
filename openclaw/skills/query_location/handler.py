# handler.py
import yaml
import os

def execute(location_name: str) -> dict:
    """
    根据地点名称返回坐标
    """
    # 加载地点库
    skill_dir = os.path.dirname(os.path.abspath(__file__))
    locations_path = os.path.join(skill_dir, "..", "..", "locations.yaml")
    
    with open(locations_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    
    locations = data.get("locations", {})
    
    if location_name in locations:
        return locations[location_name]
    else:
        # 返回友好错误提示
        available = ", ".join(locations.keys())
        return {
            "error": f"未找到地点 '{location_name}'，可用地点：{available}"
        }