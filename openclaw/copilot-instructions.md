# OpenClaw 项目 AI 助手指令

## 项目约定
- 坐标单位：x/y 为**米**，theta 为**弧度**
- 地点名称统一用**中文**（如"A教室门口"）
- 所有注释和 docstring 使用**中文**
- Skill 的 `execute()` 不直接调用 ROS2 action，只返回数据供 LLM 决策
- 错误返回统一格式：`{"error": "描述信息"}`

## 文件结构约定
- `skills/<name>/handler.py` — Skill 入口，必须包含 `execute()` 函数
- `skills/<name>/manifest.json` — 能力声明，`name` 必须与文件夹名一致
- `locations.yaml` — 地点坐标库，统一从此文件读取
- `config.toml` — OpenClaw 配置，API Key 通过环境变量注入

## 代码风格
- 使用 `os.path` 进行路径拼接，避免硬编码 `/` 或 `\`
- 对外部文件的定位通过查找项目根目录（`config.toml` 所在目录）来实现
- 依赖项必须在 `requirements.txt` 中声明
- 每个 `handler.py` 必须包含完整的 docstring

## Skill 开发规范
- 新增 skill 时同步更新 `config.toml` 的 `[skills].enabled` 列表
- `manifest.json` 中 `description` 需包含触发关键词，LLM 据此决定是否调用
- 坐标数据必须从 `locations.yaml` 获取，禁止硬编码
