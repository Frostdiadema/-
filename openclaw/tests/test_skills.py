"""
三个核心 Skill 的本地单元测试。
无需 ROS2、无需 RDK X5、无需网络 —— 纯 Python 即可运行。

用法：从项目根目录执行
    python tests/test_skills.py
"""
import os
import sys
import importlib.util


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_ROOT = os.path.join(PROJECT_ROOT, "skills")
sys.path.insert(0, PROJECT_ROOT)


def _load_skill_handler(skill_name: str):
    """
    用 importlib 从文件路径加载 handler.py，避免模块名冲突。
    三个 skill 的 handler 文件名相同但内容不同，必须用唯一 module name 加载。
    """
    handler_path = os.path.join(SKILLS_ROOT, skill_name, "handler.py")
    module_name = f"skills.{skill_name}.handler"
    spec = importlib.util.spec_from_file_location(module_name, handler_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


# ── 测试用例 ──────────────────────────────────────────

PASS = 0
FAIL = 0


def check(name: str, passed: bool, detail: str = ""):
    global PASS, FAIL
    if passed:
        PASS += 1
        print(f"  ✅ {name}")
    else:
        FAIL += 1
        print(f"  ❌ {name}  — {detail}")


def test_query_location():
    print("\n📌 测试 query_location")
    mod = _load_skill_handler("query_location")
    fn = mod.execute

    # 正常查询
    r = fn("起点")
    check("查询'起点'返回坐标", "x" in r and "y" in r, f"返回: {r}")
    check("坐标值均为数值", all(isinstance(r.get(k), (int, float)) for k in ["x", "y", "theta"]), str(r))

    r = fn("A教室门口")
    check("查询'A教室门口'存在", "error" not in r, str(r))

    r = fn("B教室门口")
    check("查询'B教室门口'存在", "error" not in r, str(r))

    # 边界：不存在的地点
    r = fn("火星")
    check("查询不存在的地点返回 error", "error" in r, str(r))
    check("错误信息包含可用地点列表", "可用地点" in r.get("error", ""), r.get("error", ""))

    # 边界：空字符串
    r = fn("")
    check("空字符串查询返回 error", "error" in r, str(r))


def test_go_home():
    print("\n📌 测试 go_home")
    # 先加载 query_location，让 go_home 中的 from handler import 能找到
    _load_skill_handler("query_location")
    # 将 query_location 目录加入 sys.path，供 go_home 的 import 使用
    sys.path.insert(0, os.path.join(SKILLS_ROOT, "query_location"))

    mod = _load_skill_handler("go_home")
    fn = mod.execute

    r = fn()
    check("无参调用返回坐标", "x" in r and "y" in r, str(r))
    check("返回的坐标值有效", all(isinstance(r.get(k, 0), (int, float)) for k in ["x", "y", "theta"]), str(r))
    check("坐标为(0,0,0)或含 warning", r.get("x") == 0.0 or "warning" in r, str(r))


def test_patrol_route():
    print("\n📌 测试 patrol_route")
    # query_location 已在上一步加载，sys.path 也已设置
    mod = _load_skill_handler("patrol_route")
    fn = mod.execute

    # 正常路径
    r = fn(["起点", "走廊拐角", "B教室门口"])
    check("正常途经点 status=ready", r.get("status") == "ready", str(r))
    check("返回 3 个 waypoints", len(r.get("waypoints", [])) == 3, str(r))
    check("每个 waypoint 含 name 和 pose", all("name" in w and "pose" in w for w in r.get("waypoints", [])), str(r))

    # 部分无效
    r = fn(["起点", "不存在的教室", "B教室门口", "圣诞老人之家"])
    check("部分无效时 status=partial", r.get("status") == "partial", str(r))
    check("返回 2 个有效 waypoints", len(r.get("waypoints", [])) == 2, str(r))
    check("invalid_waypoints 列出 2 个无效项", len(r.get("invalid_waypoints", [])) == 2, str(r))

    # 全部无效
    r = fn(["火星", "金星"])
    check("全部无效时 status=partial", r.get("status") == "partial", str(r))
    check("waypoints 为空列表", r.get("waypoints") == [], str(r))

    # 空列表
    r = fn([])
    check("空列表返回 status=empty", r.get("status") == "empty", str(r))


# ── 运行 ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("OpenClaw Skill 单元测试")
    print(f"项目根目录: {PROJECT_ROOT}")
    print("=" * 50)

    test_query_location()
    test_go_home()
    test_patrol_route()

    print("\n" + "=" * 50)
    total = PASS + FAIL
    print(f"结果: {PASS}/{total} 通过")
    if FAIL == 0:
        print("🎉 全部通过！")
    else:
        print(f"⚠️ 有 {FAIL} 项失败，请检查。")
    print("=" * 50)
    sys.exit(0 if FAIL == 0 else 1)
