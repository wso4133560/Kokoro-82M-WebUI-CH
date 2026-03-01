"""配置文件"""
import os

# 模型配置
MODEL_REPO_ID = "hexgrad/Kokoro-82M-v1.1-zh"
LANG_CODE = "z"  # 中文
SAMPLE_RATE = 24000

# 目录配置
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(BASE_DIR, "cache")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# 创建必要目录
os.makedirs(CACHE_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 语速配置
SPEED_MIN = 0.5
SPEED_MAX = 2.0
SPEED_DEFAULT = 1.0

# 文本长度配置（可选限制，0 表示无限制）
MAX_TEXT_LENGTH = 0  # 0 = 无限制

# 中文声音列表（100个说话人 + 3个英文声音）
CHINESE_VOICES = (
    [f"zf_{i:03d}" for i in range(1, 56)]  # 中文女声 1-55
    + [f"zm_{i:03d}" for i in range(1, 46)]  # 中文男声 1-45
    + ["af_maple", "af_sol", "bf_vale"]  # 英文声音
)

# 默认声音
DEFAULT_VOICE = "zf_001"
