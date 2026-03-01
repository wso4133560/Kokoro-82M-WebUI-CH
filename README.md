# 中文 TTS Web 应用

基于 Kokoro-82M-v1.1-zh 模型的中文文本转语音 Web 应用。

## 特性

- 🎙️ 103 个说话人声音（55 中文女声 + 45 中文男声 + 3 英文声音）
- ⚡ 轻量级模型（82M 参数）
- 🚀 支持 CUDA 加速
- 🌐 简洁的 Web 界面
- 🎵 24kHz 高质量音频输出
- 📝 支持任意长度文本（自动分段拼接）

## 快速开始

### 1. 系统要求

- Python 3.8+
- CUDA 11.8+ (可选，用于 GPU 加速)
- espeak-ng

### 2. 安装

运行部署脚本：

```bash
./deploy.sh
```

或手动安装：

```bash
# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装系统依赖
sudo apt-get install -y espeak-ng

# 安装 PyTorch (CUDA)
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu118

# 安装项目依赖
pip install -r requirements.txt
```

### 3. 运行

```bash
python app.py
```

访问: http://localhost:7860

## 项目结构

```
.
├── app.py              # Gradio 主应用
├── tts_engine.py       # TTS 引擎封装
├── config.py           # 配置文件
├── requirements.txt    # 依赖清单
├── deploy.sh           # 部署脚本
├── outputs/            # 音频输出目录
└── cache/              # 模型缓存目录
```

## 使用说明

1. 在文本框中输入中文文本
2. 选择声音：
   - `zf_001` ~ `zf_055`: 中文女声
   - `zm_001` ~ `zm_045`: 中文男声
   - `af_maple`, `af_sol`, `bf_vale`: 英文声音
3. 调整语速（0.5-2.0）
4. 点击"生成语音"按钮
5. 播放或下载生成的音频

## 技术栈

- **模型**: Kokoro-82M-v1.1-zh
- **框架**: PyTorch, Gradio
- **音频**: soundfile, numpy

## 参考资料

- [Kokoro-82M-v1.1-zh 模型](https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh)
- [Kokoro GitHub](https://github.com/hexgrad/kokoro)

## 许可证

Apache License 2.0
