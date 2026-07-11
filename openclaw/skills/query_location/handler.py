# handler.py
import yaml
import os


def _find_project_root() -> str:
    """
    从当前文件向上查找包含 config.toml 的项目根目录。
    兜底：向上最多 5 层，仍未找到则回退到 os.getcwd()。
    """
    current = os.path.dirname(os.path.abspath(__file__))
    for _ in range(5):
        if os.path.isfile(os.path.join(current, "config.toml")):
            return current
        parent = os.path.dirname(current)
        if parent == current:  # 已到文件系统根
            break
        current = parent
    # 兜底：假设工作目录即项目根
    return os.getcwd()


def execute(location_name: str) -> dict:
    """
    根据地点名称返回对应的地图坐标（x, y, theta）。
    坐标来源于项目根目录下的 locations.yaml。
    """
    project_root = _find_project_root()
    locations_path = os.path.join(project_root, "locations.yaml")

    if not os.path.isfile(locations_path):
        return {"error": f"locations.yaml 未找到，请确认项目根目录存在该文件（检测到根目录: {project_root}）"}

    with open(locations_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    locations = data.get("locations", {}) if data else {}

    if location_name in locations:
        return locations[location_name]

    available = ", ".join(locations.keys())
    return {
        "error": f"未找到地点 '{location_name}'，可用地点：{available}"
    }