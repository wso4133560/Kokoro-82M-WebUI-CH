#!/usr/bin/env python3
"""测试长文本 TTS 生成"""

import sys
import numpy as np

try:
    from tts_engine import KokoroTTSEngine
    from config import DEFAULT_VOICE

    print("=== 长文本 TTS 测试 ===\n")

    # 初始化引擎
    print("1. 初始化 TTS 引擎...")
    engine = KokoroTTSEngine()
    print(f"   ✅ 引擎初始化成功 (设备: {engine.device})\n")

    # 测试短文本
    print("2. 测试短文本...")
    short_text = "你好世界，这是一个简单的测试。"
    audio_data, sample_rate = engine.synthesize(short_text, DEFAULT_VOICE, 1.0)
    print(f"   ✅ 短文本合成成功")
    print(f"   - 文本长度: {len(short_text)} 字符")
    print(f"   - 音频长度: {len(audio_data)} 采样点")
    print(f"   - 音频时长: {len(audio_data) / sample_rate:.2f} 秒\n")

    # 测试中等长度文本
    print("3. 测试中等长度文本...")
    medium_text = """
    人工智能技术正在快速发展，深度学习模型在各个领域都取得了显著的成果。
    文本转语音技术作为人工智能的重要应用之一，已经广泛应用于智能助手、
    有声读物、无障碍辅助等多个场景。Kokoro 模型以其轻量级和高质量的特点，
    为开发者提供了一个优秀的开源解决方案。
    """
    audio_data, sample_rate = engine.synthesize(medium_text, DEFAULT_VOICE, 1.0)
    print(f"   ✅ 中等文本合成成功")
    print(f"   - 文本长度: {len(medium_text)} 字符")
    print(f"   - 音频长度: {len(audio_data)} 采样点")
    print(f"   - 音频时长: {len(audio_data) / sample_rate:.2f} 秒\n")

    # 测试长文本
    print("4. 测试长文本...")
    long_text = """
    在当今这个信息爆炸的时代，人工智能技术已经渗透到我们生活的方方面面。
    从智能手机的语音助手，到自动驾驶汽车，再到医疗诊断系统，人工智能正在
    改变着我们的生活方式和工作方式。

    文本转语音技术，也称为语音合成技术，是人工智能领域的一个重要分支。
    它能够将文字信息转换为自然流畅的语音输出，为视障人士提供了重要的
    辅助工具，也为有声读物、语音导航、智能客服等应用场景提供了技术支持。

    传统的语音合成技术主要依赖于拼接式合成和参数式合成。拼接式合成通过
    预先录制大量的语音片段，然后根据需要进行拼接，虽然音质较好，但灵活性
    较差。参数式合成则通过数学模型来生成语音，虽然灵活性高，但音质往往
    不够自然。

    近年来，随着深度学习技术的发展，基于神经网络的语音合成技术取得了
    突破性进展。这些新技术能够生成更加自然、流畅的语音，同时还能够
    模拟不同的说话风格和情感表达。Kokoro 模型就是这样一个优秀的例子，
    它以仅仅八千两百万个参数，就实现了接近大型模型的语音质量。

    展望未来，语音合成技术还将继续发展。我们可以期待更加个性化的语音
    定制服务，更加自然的情感表达，以及更加高效的模型架构。这些进步将
    使得语音合成技术在更多领域得到应用，为人们的生活带来更多便利。
    """
    audio_data, sample_rate = engine.synthesize(long_text, DEFAULT_VOICE, 1.0)
    print(f"   ✅ 长文本合成成功")
    print(f"   - 文本长度: {len(long_text)} 字符")
    print(f"   - 音频长度: {len(audio_data)} 采样点")
    print(f"   - 音频时长: {len(audio_data) / sample_rate:.2f} 秒\n")

    # 保存长文本音频
    filepath = engine.save_audio(audio_data, "long_text_test.wav")
    print(f"   ✅ 音频已保存: {filepath}\n")

    print("=== 所有测试通过 ✅ ===")
    print("\n提示: 现在支持任意长度的文本，所有音频片段会自动拼接")

except Exception as e:
    print(f"\n❌ 测试失败: {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
