"""
locations.yaml 管理工具。
本地即可使用——添加/更新/查询/列出地点坐标，无需连接机器人。

用法：
    python scripts/manage_locations.py list
    python scripts/manage_locations.py get "A教室门口"
    python scripts/manage_locations.py set "A教室门口" 1.5 3.2 0.0
    python scripts/manage_locations.py delete "A教室门口"
"""
import yaml
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCATIONS_FILE = os.path.join(PROJECT_ROOT, "locations.yaml")


def load() -> dict:
    if not os.path.isfile(LOCATIONS_FILE):
        return {"locations": {}}
    with open(LOCATIONS_FILE, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {"locations": {}}


def save(data: dict):
    with open(LOCATIONS_FILE, "w", encoding="utf-8") as f:
        f.write("# locations.yaml\n")
        f.write("# 地点坐标库 - 等组员B建完图后替换真实坐标\n\n")
        yaml.dump(data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)


def cmd_list(data: dict):
    locs = data.get("locations", {})
    if not locs:
        print("(空) — 还没有录入任何地点")
        return
    print(f"{'地点名称':<16} {'x':>6} {'y':>6} {'theta':>6}")
    print("-" * 38)
    for name, pos in locs.items():
        print(f"{name:<16} {pos['x']:>6.2f} {pos['y']:>6.2f} {pos['theta']:>6.2f}")
    print(f"\n共 {len(locs)} 个地点")


def cmd_get(data: dict, name: str):
    locs = data.get("locations", {})
    if name in locs:
        p = locs[name]
        print(f"{name}: x={p['x']}, y={p['y']}, theta={p['theta']}")
    else:
        print(f"❌ 未找到 '{name}'")
        if locs:
            print(f"可用地点: {', '.join(locs.keys())}")
        sys.exit(1)


def cmd_set(data: dict, name: str, x: float, y: float, theta: float):
    data.setdefault("locations", {})[name] = {"x": x, "y": y, "theta": theta}
    save(data)
    print(f"✅ 已更新: {name} → x={x}, y={y}, theta={theta}")


def cmd_delete(data: dict, name: str):
    if name in data.get("locations", {}):
        del data["locations"][name]
        save(data)
        print(f"✅ 已删除: {name}")
    else:
        print(f"❌ 未找到 '{name}'")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    action = sys.argv[1]
    data = load()

    if action == "list":
        cmd_list(data)
    elif action == "get" and len(sys.argv) >= 3:
        cmd_get(data, sys.argv[2])
    elif action == "set" and len(sys.argv) >= 6:
        cmd_set(data, sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]))
    elif action == "delete" and len(sys.argv) >= 3:
        cmd_delete(data, sys.argv[2])
    else:
        print(f"未知命令或参数不足: {sys.argv}")
        print(__doc__)
        sys.exit(1)
