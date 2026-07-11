# OpenClaw 部署笔记

## 接口约定
- 坐标单位：x/y为米，theta为弧度
- 地点名称统一用中文（如"A教室门口"）

## 待办
- [ ] 等组员B建完图，替换 locations.yaml 中的真实坐标
- [ ] 等组员B的ROS2环境就绪，验证ROSClaw能力发现

## 关键命令
# 安装OpenClaw
curl -fsSL https://openclaw.ai/install.sh | bash

# 配置DeepSeek
openclaw config set models.providers.deepseek '{"baseUrl":"https://api.deepseek.com/v1","apiKey":"你的Key","model":"deepseek-chat"}'

# 启动网关
openclaw start