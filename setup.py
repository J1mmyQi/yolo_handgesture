#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLOv5 手势识别系统安装脚本
Python 3.12 兼容版本
"""

import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """安装项目依赖"""
    print("🔧 正在安装项目依赖...")
    
    # 检查Python版本
    if sys.version_info < (3, 8):
        print("❌ 错误：需要Python 3.8或更高版本")
        sys.exit(1)
    
    print(f"✅ Python版本: {sys.version}")
    
    # 升级pip
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        print("✅ pip已升级")
    except subprocess.CalledProcessError:
        print("⚠️ pip升级失败，继续安装依赖...")
    
    # 安装依赖
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ 依赖安装完成")
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖安装失败: {e}")
        sys.exit(1)

def check_installation():
    """检查安装是否成功"""
    print("\n🔍 检查安装状态...")
    
    required_packages = [
        "torch", "torchvision", "opencv-python", "numpy", 
        "PyQt5", "ultralytics", "matplotlib"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - 未安装")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️ 缺少包: {', '.join(missing_packages)}")
        print("请运行: pip install " + " ".join(missing_packages))
        return False
    else:
        print("\n🎉 所有依赖安装成功！")
        return True

def main():
    """主函数"""
    print("🚀 YOLOv5 手势识别系统安装程序")
    print("=" * 50)
    
    # 安装依赖
    install_requirements()
    
    # 检查安装
    if check_installation():
        print("\n📝 使用说明:")
        print("1. GUI版本: python gui.py")
        print("2. 命令行版本: python inference_gesture.py")
        print("3. 训练模型: cd yolov5 && python train.py --data ../YOLOv5-Hand-Gesture.v2i.yolov5pytorch/data.yaml --weights yolov5s.pt --epochs 100")
        print("\n🎯 项目已准备就绪！")
    else:
        print("\n❌ 安装未完成，请检查错误信息")

if __name__ == "__main__":
    main() 