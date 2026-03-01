"""TTS 引擎封装"""
import os
import torch
import numpy as np
import soundfile as sf
from datetime import datetime
from kokoro import KPipeline
from config import (
    MODEL_REPO_ID,
    LANG_CODE,
    SAMPLE_RATE,
    OUTPUT_DIR,
    DEFAULT_VOICE,
    SPEED_DEFAULT
)


class KokoroTTSEngine:
    """Kokoro TTS 引擎"""

    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.pipeline = None
        self._load_model()

    def _load_model(self):
        """加载模型"""
        try:
            print(f"正在加载模型到 {self.device}...")
            self.pipeline = KPipeline(
                lang_code=LANG_CODE,
                repo_id=MODEL_REPO_ID
            )
            print("模型加载成功")
        except Exception as e:
            raise RuntimeError(f"模型加载失败: {str(e)}")

    def synthesize(self, text: str, voice: str = DEFAULT_VOICE, speed: float = SPEED_DEFAULT):
        """
        合成语音

        Args:
            text: 输入文本
            voice: 声音 ID
            speed: 语速

        Returns:
            (audio_array, sample_rate) 元组
        """
        if not text or not text.strip():
            raise ValueError("文本不能为空")

        try:
            generator = self.pipeline(text, voice=voice, speed=speed)

            # 收集所有音频片段
            audio_segments = []
            for _, _, audio in generator:
                # 转换为 numpy array（如果是 Tensor）
                if isinstance(audio, torch.Tensor):
                    audio = audio.cpu().numpy()
                audio_segments.append(audio)

            if not audio_segments:
                raise RuntimeError("音频生成失败")

            # 拼接所有音频片段
            if len(audio_segments) == 1:
                audio_data = audio_segments[0]
            else:
                audio_data = np.concatenate(audio_segments)

            return audio_data, SAMPLE_RATE

        except Exception as e:
            raise RuntimeError(f"语音合成失败: {str(e)}")

    def save_audio(self, audio_data, filename: str = None):
        """
        保存音频文件

        Args:
            audio_data: 音频数据
            filename: 文件名（可选）

        Returns:
            保存的文件路径
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tts_{timestamp}.wav"

        filepath = os.path.join(OUTPUT_DIR, filename)
        sf.write(filepath, audio_data, SAMPLE_RATE)
        return filepath
