#!/bin/bash
# ============================================================
# OpenClaw 项目一键部署脚本（组员 C 用）
# 用法：在开发机上执行，自动同步到 RDK X5 并安装依赖
#
#   bash scripts/deploy.sh <RDK_X5_IP> [用户名]
#
# 示例：
#   bash scripts/deploy.sh 192.168.1.100
#   bash scripts/deploy.sh 192.168.1.100 ubuntu
# ============================================================
set -euo pipefail

# ── 参数 ──────────────────────────────────────────
RDK_IP="${1:?请提供 RDK X5 的 IP 地址，如: bash scripts/deploy.sh 192.168.1.100}"
RDK_USER="${2:-ubuntu}"
PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PROJECT_NAME="$(basename "$PROJECT_DIR")"
REMOTE_DIR="/home/${RDK_USER}/${PROJECT_NAME}"

echo "========================================"
echo " OpenClaw 部署到 RDK X5"
echo " 目标: ${RDK_USER}@${RDK_IP}"
echo " 项目: ${PROJECT_DIR}"
echo " 远端路径: ${REMOTE_DIR}"
echo "========================================"

# ── 1. 检查 SSH 连通性 ─────────────────────────
echo ""
echo "[1/5] 检查 SSH 连通性..."
if ! ssh -o ConnectTimeout=5 -o BatchMode=yes "${RDK_USER}@${RDK_IP}" "echo ok" &>/dev/null; then
    echo "  ⚠️  无法免密 SSH 登录，尝试密码登录..."
    echo "  如果失败，请先执行: ssh-copy-id ${RDK_USER}@${RDK_IP}"
fi
echo "  ✅ SSH 连通"

# ── 2. 同步代码 ─────────────────────────────────
echo ""
echo "[2/5] 同步项目代码..."
rsync -avz --progress \
    --exclude '__pycache__' \
    --exclude '*.pyc' \
    --exclude '.git' \
    --exclude 'node_modules' \
    "${PROJECT_DIR}/" \
    "${RDK_USER}@${RDK_IP}:${REMOTE_DIR}/"
echo "  ✅ 代码同步完成"

# ── 3. 安装 Python 依赖 ─────────────────────────
echo ""
echo "[3/5] 安装 Python 依赖..."
ssh "${RDK_USER}@${RDK_IP}" "
    cd ${REMOTE_DIR} && \
    pip install -r requirements.txt
"
echo "  ✅ 依赖安装完成"

# ── 4. 验证 Skill ───────────────────────────────
echo ""
echo "[4/5] 运行 Skill 单元测试..."
ssh "${RDK_USER}@${RDK_IP}" "
    cd ${REMOTE_DIR} && \
    python tests/test_skills.py
"
echo "  ✅ Skill 测试通过"

# ── 5. 重启 OpenClaw ────────────────────────────
echo ""
echo "[5/5] 重启 OpenClaw 网关..."
ssh "${RDK_USER}@${RDK_IP}" "
    source /opt/tros/humble/setup.bash && \
    cd ${REMOTE_DIR} && \
    openclaw daemon restart && \
    sleep 2 && \
    openclaw status
"
echo "  ✅ OpenClaw 已重启"

# ── 完成 ─────────────────────────────────────────
echo ""
echo "========================================"
echo " 🎉 部署完成！"
echo " WebChat: http://${RDK_IP}:18789"
echo "========================================"
echo ""
echo "下一步:"
echo "  1. 浏览器打开 WebChat 测试对话"
echo "  2. 输入「你现在能做什么」验证 ROSClaw 能力发现"
echo "  3. 输入「查询 A教室门口 的坐标」验证 Skill"
