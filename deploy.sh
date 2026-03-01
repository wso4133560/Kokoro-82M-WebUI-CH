#!/bin/bash
# 部署脚本

set -e

echo "=== 中文 TTS 应用部署 ==="

# 1. 创建虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 2. 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 3. 安装系统依赖
echo "检查系统依赖..."
if ! command -v espeak-ng &> /dev/null; then
    echo "安装 espeak-ng..."
    sudo apt-get update
    sudo apt-get install -y espeak-ng
fi

# 4. 安装 PyTorch (CUDA 版本)
echo "安装 PyTorch..."
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu118

# 5. 安装其他依赖
echo "安装项目依赖..."
pip install kokoro>=0.9.4 soundfile gradio>=4.0.0 numpy "misaki[zh]"

echo "=== 部署完成 ==="
echo "运行应用: python app.py"
