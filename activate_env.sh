#!/bin/bash
# 虚拟环境激活脚本

echo "🚀 激活YOLOv5手势识别系统虚拟环境..."

# 检查虚拟环境是否存在
if [ ! -d "venv" ]; then
    echo "❌ 虚拟环境不存在，正在创建..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 检查Python版本
echo "✅ Python版本: $(python --version)"

# 检查关键依赖
echo "🔍 检查关键依赖..."
python -c "import torch; print(f'✅ PyTorch: {torch.__version__}')"
python -c "import cv2; print(f'✅ OpenCV: {cv2.__version__}')"
python -c "import PyQt5; print('✅ PyQt5: 已安装')"
python -c "import ultralytics; print(f'✅ Ultralytics: {ultralytics.__version__}')"

echo ""
echo "🎯 虚拟环境已激活！"
echo "📝 使用说明:"
echo "  - GUI版本: python main.py"
echo "  - 命令行版本: python inference_gesture.py"
echo "  - 退出虚拟环境: deactivate"
echo ""
