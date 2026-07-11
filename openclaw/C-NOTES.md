# 组员 C 工作速查卡

## 🟢 现在就能做（无需 RDK X5 网络）

- [ ] **运行本地测试**
  ```
  cd openclaw/
  pip install -r requirements.txt
  python tests/test_skills.py
  ```
  预期：14 项测试全部通过 ✅

- [ ] **管理 locations.yaml**（为建图后快速录入坐标做准备）
  ```
  python scripts/manage_locations.py list                    # 查看当前地点
  python scripts/manage_locations.py set "A教室门口" 1.5 3.2 0.0  # 添加/更新
  python scripts/manage_locations.py get "A教室门口"         # 查询
  python scripts/manage_locations.py delete "旧地点"         # 删除
  ```

- [ ] **确认 config.toml 配置正确**
  - `models.default = "deepseek"` ✅
  - `skills.enabled` 包含全部 3 个 skill ✅
  - API Key 通过 `DEEPSEEK_API_KEY` 环境变量注入 ✅

- [ ] **本地验证 OpenClaw**（如果开发机上也装了 OpenClaw）
  ```
  openclaw start
  # 浏览器打开 http://localhost:18789
  ```

- [ ] **研读 ROSClaw 文档**
  仓库: GitHub 搜索 `ROSClaw`（arXiv:2603.26997）
  重点关注：8 个标准工具的 JSON Schema、插件配置方式

- [ ] **准备接口约定表**
  与组员 B 确认:
  - ROS2 话题列表: `/cmd_vel` `/odom` `/imu` `/scan` `/map`
  - A/B 教室在地图上的坐标（建图后填入 locations.yaml）
  - 串口设备路径（通常是 `/dev/ttyUSB0`）

## 🟡 网络通了立即做

- [ ] SSH 到 RDK X5：`ssh ubuntu@<IP>`
- [ ] 在 RDK X5 上装 Node.js（nvm → v22）
- [ ] 运行 `bash scripts/deploy.sh <IP>` 一键部署
- [ ] 装 ROSClaw 插件
- [ ] `openclaw start` → 访问 WebChat

## 🔴 组员 B 的 ROS2 就绪后做

- [ ] 确认 8 个 ROS2 话题正常
- [ ] 部署 ROSClaw → 验证能力发现
- [ ] 4 级渐进测试（查询 → Skill → 硬坐标导航 → 自然语言导航）
- [ ] 自然语言 A→B 导航验收（成功率 ≥ 70%）

## 📁 关键文件索引

| 文件 | 用途 |
|------|------|
| `config.toml` | OpenClaw 主配置 |
| `locations.yaml` | 地点坐标库 |
| `skills/query_location/handler.py` | 地点→坐标 |
| `skills/go_home/handler.py` | 一键回家 |
| `skills/patrol_route/handler.py` | 路径巡逻 |
| `tests/test_skills.py` | 本地单元测试 |
| `scripts/deploy.sh` | 一键部署脚本 |
| `scripts/manage_locations.py` | 坐标管理工具 |
