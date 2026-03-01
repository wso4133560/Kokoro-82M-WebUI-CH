#!/usr/bin/env python3
"""环境验证脚本"""

import sys


def check_cuda():
    """检查 CUDA 可用性"""
    try:
        import torch
        cuda_available = torch.cuda.is_available()
        if cuda_available:
            print(f"✅ CUDA 可用 (设备: {torch.cuda.get_device_name(0)})")
        else:
            print("⚠️  CUDA 不可用，将使用 CPU 模式")
        return True
    except ImportError:
        print("❌ PyTorch 未安装")
        return False


def check_espeak():
    """检查 espeak-ng"""
    import subprocess
    try:
        result = subprocess.run(
            ["espeak-ng", "--version"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print(f"✅ espeak-ng 已安装")
            return True
        else:
            print("❌ espeak-ng 未正确安装")
            return False
    except FileNotFoundError:
        print("❌ espeak-ng 未安装")
        return False


def check_dependencies():
    """检查 Python 依赖"""
    required = ["torch", "gradio", "soundfile", "numpy", "kokoro"]
    missing = []

    for package in required:
        try:
            __import__(package)
            print(f"✅ {package} 已安装")
        except ImportError:
            print(f"❌ {package} 未安装")
            missing.append(package)

    return len(missing) == 0


def main():
    print("=== 环境验证 ===\n")

    checks = [
        check_cuda(),
        check_espeak(),
        check_dependencies()
    ]

    print("\n=== 验证结果 ===")
    if all(checks):
        print("✅ 所有检查通过，可以运行应用")
        return 0
    else:
        print("❌ 部分检查失败，请先完成环境配置")
        return 1


if __name__ == "__main__":
    sys.exit(main())
