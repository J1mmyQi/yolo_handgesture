#!/bin/bash
# YOLOv8 手势识别系统启动脚本

echo "🚀 启动YOLOv8手势识别系统..."

# 检查虚拟环境是否激活
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "⚠️ 虚拟环境未激活，正在激活..."
    source venv/bin/activate
fi

# 检查依赖
echo "🔍 检查依赖..."
python -c "import torch, cv2, PyQt5, ultralytics" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ 依赖检查失败，请先安装依赖"
    echo "运行: pip install -r requirements.txt"
    exit 1
fi

echo "✅ 依赖检查通过"
echo "🎯 启动YOLOv8主程序..."

# 启动YOLOv8 GUI
python main_v8.py
