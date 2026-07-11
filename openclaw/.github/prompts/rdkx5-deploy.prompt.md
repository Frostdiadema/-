---
name: rdkx5-deploy
description: "将 OpenClaw 项目部署到 RDK X5 机器人。Use when: 部署到机器人, RDK X5 上线, scp 同步代码, 启动 openclaw 网关"
argument-hint: '[target_ip]'
---

# RDK X5 部署流程

目标机器人 IP：{{target_ip}}

## 1. 同步代码到 RDK X5

```bash
# 从开发机同步项目到 RDK X5
rsync -avz --exclude '__pycache__' --exclude '.git' \
  ./ root@{{target_ip}}:/home/root/openclaw-project/
```

## 2. SSH 到 RDK X5

```bash
ssh root@{{target_ip}}
```

## 3. 安装依赖

```bash
cd /home/root/openclaw-project
pip install -r requirements.txt
```

## 4. 配置环境变量

```bash
# 在 RDK X5 上设置 DeepSeek API Key
export DEEPSEEK_API_KEY="sk-xxxx"
# 建议写入 ~/.bashrc 以持久化
echo 'export DEEPSEEK_API_KEY="sk-xxxx"' >> ~/.bashrc
source ~/.bashrc
```

## 5. 验证 ROS2 环境

```bash
source /opt/ros/humble/setup.bash
# 检查底盘 driver 是否正常
ros2 topic list | grep cmd_vel
```

## 6. 启动 OpenClaw 网关

```bash
cd /home/root/openclaw-project
openclaw start
```

## 7. 验证 Skill 加载

```bash
# 查看日志确认所有 skill 加载成功
openclaw logs --tail 50
```

## 8. 功能测试

依次测试三个核心 skill：
1. **query_location**：查询"A教室门口"坐标
2. **go_home**：返回起点坐标
3. **patrol_route**：输入 `["A教室门口", "走廊拐角", "B教室门口"]` 验证路径

## 回滚步骤

```bash
openclaw stop          # 停止网关
# 如需完全清理：
# rm -rf /home/root/openclaw-project
```
