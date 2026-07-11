---
name: openclaw-deploy-check
description: "OpenClaw 项目开发助手 — 校验 Skill 代码规范、检查 manifest.json 合规性、准备 RDK X5 部署清单。Use when: 审查 OpenClaw skill 代码, 部署前检查, 验证 handler.py 和 manifest.json, RDK X5 机器人上线准备, OpenClaw 项目健康检查"
argument-hint: '[check|deploy|fix]'
---

# OpenClaw 项目开发助手

对 OpenClaw 机器人导航项目进行代码规范校验与 RDK X5 部署前检查。

## When to Use

- 新增或修改 `skills/*/handler.py` / `manifest.json` 后需校验
- RDK X5 机器人部署上线前的最终检查
- 怀疑 skill 未被正确加载或调用时排查问题
- 审查项目整体健康状态

## Procedure

### 1. Skill 代码规范校验

对每个 `skills/<name>/` 逐一检查：

#### 1.1 结构完整性
- [ ] 存在 `handler.py`（入口文件）
- [ ] 存在 `manifest.json`（能力声明）
- [ ] `manifest.json` 中 `name` 与文件夹名一致
- [ ] 如使用第三方库，项目根存在 `requirements.txt` 声明依赖

#### 1.2 handler.py 检查清单
- [ ] `execute()` 函数签名与 `manifest.json` 中 `input_schema` 一致
- [ ] 有完整的 docstring 说明功能
- [ ] 不使用硬编码路径（用 `os.path` 或配置注入）
- [ ] 异常路径有明确的错误返回（`{"error": "..."}` 格式）
- [ ] 不直接调用 ROS2 action，只返回数据供 LLM 决策

#### 1.3 manifest.json 检查清单
- [ ] `name` 字段：1-64 字符，小写字母 + 下划线
- [ ] `description` 字段：清晰描述能力（LLM 据此决定是否调用）
- [ ] `input_schema`：类型正确，`required` 字段准确
- [ ] 无参 skill 的 `input_schema.properties` 设为 `{}`
- [ ] 有返回值的 skill 声明了 `output_schema`

### 2. 项目级配置校验

#### 2.1 config.toml
- [ ] `[skills].enabled` 列表包含所有期望激活的 skill
- [ ] `[models]` 配置完整（`default` + provider 参数）
- [ ] API Key 未硬编码（使用环境变量）
- [ ] `[gateway].port` 不与系统其他服务冲突

#### 2.2 locations.yaml
- [ ] 坐标单位标注清晰（x/y: 米, theta: 弧度）
- [ ] 无重复的地点名称
- [ ] 占位坐标已标记待替换

#### 2.3 依赖管理
- [ ] `requirements.txt` 覆盖所有 `handler.py` 中的 `import`
- [ ] Python 版本兼容（≥3.8）
- [ ] 关键包版本已固定（如 `pyyaml>=6.0`）

### 3. RDK X5 部署前检查清单

#### 3.1 环境准备
- [ ] RDK X5 已刷写 Ubuntu 22.04 + ROS2 Humble
- [ ] 已安装 OpenClaw 网关：`curl -fsSL https://openclaw.ai/install.sh | bash`
- [ ] ROS2 环境已 source：`source /opt/ros/humble/setup.bash`
- [ ] 机器人底盘 ROS2 driver 正常运行

#### 3.2 网络连通性
- [ ] RDK X5 可访问 DeepSeek API（`api.deepseek.com`）
- [ ] OpenClaw 网关端口（默认 18789）未被防火墙拦截
- [ ] 同一局域网内开发机可 `ssh` 到 RDK X5

#### 3.3 项目部署
- [ ] 项目文件已同步到 RDK X5（`rsync` / `scp`）
- [ ] `pip install -r requirements.txt` 执行成功
- [ ] `openclaw start` 网关正常启动
- [ ] 日志无 skill 加载错误

#### 3.4 功能验证
- [ ] `query_location`：输入已知地点返回正确坐标
- [ ] `go_home`：返回起点坐标 (0, 0, 0)
- [ ] `patrol_route`：返回的 waypoints 列表与输入一致
- [ ] LLM 能正确决策调用哪个 skill（语义匹配测试）

### 4. 常见问题排查

| 症状 | 可能原因 | 检查方法 |
|------|----------|----------|
| Skill 未被 LLM 调用 | `description` 不够描述性 | 确认 description 包含触发关键词 |
| `ModuleNotFoundError` | 缺少 `requirements.txt` | `pip list \| grep -i <包名>` |
| 坐标返回错误 | `locations.yaml` 未同步 | 对比开发机与 RDK X5 上的文件 |
| 网关启动失败 | 端口冲突 / API Key 无效 | `lsof -i :18789` / 检查环境变量 |

## References

- OpenClaw 安装文档: https://openclaw.ai/docs
- RDK X5 用户手册: https://developer.d-robotics.cc/
- 项目 README: [../README.md](../../README.md)
