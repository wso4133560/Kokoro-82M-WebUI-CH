#!/usr/bin/env python3
"""测试 TTS 引擎"""

import sys
import numpy as np

try:
    from tts_engine import KokoroTTSEngine
    from config import DEFAULT_VOICE

    print("=== TTS 引擎测试 ===\n")

    # 初始化引擎
    print("1. 初始化 TTS 引擎...")
    engine = KokoroTTSEngine()
    print(f"   ✅ 引擎初始化成功 (设备: {engine.device})\n")

    # 测试语音合成
    print("2. 测试语音合成...")
    test_text = "你好世界"
    audio_data, sample_rate = engine.synthesize(test_text, DEFAULT_VOICE, 1.0)
    print(f"   ✅ 语音合成成功")
    print(f"   - 采样率: {sample_rate} Hz")
    print(f"   - 数据类型: {type(audio_data)}")
    print(f"   - 数据形状: {audio_data.shape if hasattr(audio_data, 'shape') else 'N/A'}")

    # 验证数据类型
    if isinstance(audio_data, np.ndarray):
        print(f"   ✅ 数据类型正确 (numpy.ndarray)\n")
    else:
        print(f"   ❌ 数据类型错误: {type(audio_data)}\n")
        sys.exit(1)

    # 测试保存音频
    print("3. 测试保存音频...")
    filepath = engine.save_audio(audio_data, "test_output.wav")
    print(f"   ✅ 音频保存成功: {filepath}\n")

    print("=== 所有测试通过 ✅ ===")

except Exception as e:
    print(f"\n❌ 测试失败: {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
