"""Gradio Web 应用"""
import gradio as gr
from tts_engine import KokoroTTSEngine
from config import (
    CHINESE_VOICES,
    DEFAULT_VOICE,
    SPEED_MIN,
    SPEED_MAX,
    SPEED_DEFAULT
)


# 初始化 TTS 引擎
try:
    tts_engine = KokoroTTSEngine()
    init_status = f"✅ 模型加载成功 (设备: {tts_engine.device})"
except Exception as e:
    tts_engine = None
    init_status = f"❌ 模型加载失败: {str(e)}"


def generate_speech(text: str, voice: str, speed: float):
    """
    生成语音回调函数

    Args:
        text: 输入文本
        voice: 声音 ID
        speed: 语速

    Returns:
        (audio_data, status_message) 元组
    """
    if tts_engine is None:
        return None, "❌ TTS 引擎未初始化"

    try:
        # 合成语音
        audio_data, sample_rate = tts_engine.synthesize(text, voice, speed)

        # 保存音频
        filepath = tts_engine.save_audio(audio_data)

        status = f"✅ 生成成功！文件已保存: {filepath}"
        return (sample_rate, audio_data), status

    except ValueError as e:
        return None, f"❌ 输入错误: {str(e)}"
    except Exception as e:
        return None, f"❌ 生成失败: {str(e)}"


# 创建 Gradio 界面
with gr.Blocks(title="中文 TTS - Kokoro") as app:
    gr.Markdown("# 🎙️ 中文文本转语音")
    gr.Markdown("基于 Kokoro-82M-v1.1-zh 模型")

    # 显示初始化状态
    gr.Markdown(f"**状态**: {init_status}")

    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(
                label="输入文本",
                placeholder="请输入要转换的中文文本...",
                lines=5,
                max_lines=10
            )

            voice_dropdown = gr.Dropdown(
                choices=CHINESE_VOICES,
                value=DEFAULT_VOICE,
                label="选择声音"
            )

            speed_slider = gr.Slider(
                minimum=SPEED_MIN,
                maximum=SPEED_MAX,
                value=SPEED_DEFAULT,
                step=0.1,
                label="语速"
            )

            generate_btn = gr.Button("🎵 生成语音", variant="primary")

        with gr.Column():
            audio_output = gr.Audio(
                label="生成的语音",
                type="numpy"
            )

            status_output = gr.Textbox(
                label="状态",
                interactive=False
            )

    # 绑定事件
    generate_btn.click(
        fn=generate_speech,
        inputs=[text_input, voice_dropdown, speed_slider],
        outputs=[audio_output, status_output]
    )

    # 示例
    gr.Examples(
        examples=[
            ["你好世界，欢迎使用中文语音合成系统。", DEFAULT_VOICE, 1.0],
            ["人工智能技术正在改变我们的生活方式。", "zf_002", 1.2],
            ["春眠不觉晓，处处闻啼鸟。夜来风雨声，花落知多少。", "zm_001", 0.9],
        ],
        inputs=[text_input, voice_dropdown, speed_slider]
    )


if __name__ == "__main__":
    app.launch(server_name="0.0.0.0", server_port=7860)
