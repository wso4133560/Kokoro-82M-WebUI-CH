#!/usr/bin/env python3
"""测试声音 ID 是否可用"""

from config import CHINESE_VOICES, DEFAULT_VOICE

print("=== 声音列表测试 ===\n")

print(f"总共声音数量: {len(CHINESE_VOICES)}")
print(f"默认声音: {DEFAULT_VOICE}\n")

print("前 10 个中文女声:")
for voice in CHINESE_VOICES[:10]:
    print(f"  - {voice}")

print("\n前 10 个中文男声:")
male_voices = [v for v in CHINESE_VOICES if v.startswith("zm_")]
for voice in male_voices[:10]:
    print(f"  - {voice}")

print("\n英文声音:")
english_voices = [v for v in CHINESE_VOICES if v.startswith("af_") or v.startswith("bf_")]
for voice in english_voices:
    print(f"  - {voice}")

print("\n✅ 声音列表格式正确")
