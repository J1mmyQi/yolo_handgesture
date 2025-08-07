# YOLOv5 手势识别系统

基于YOLOv5的手势识别系统，支持Python 3.12。

## 🚀 快速开始

### 1. 环境要求
- Python 3.8+
- macOS/Linux/Windows

### 2. 安装依赖

#### 方法一：使用虚拟环境（推荐）
```bash
# 激活虚拟环境
./activate_env.sh

# 或者手动创建和激活
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

#### 方法二：使用安装脚本
```bash
python setup.py
```

#### 方法三：手动安装
```bash
pip install -r requirements.txt
```

### 3. 运行程序

#### GUI版本（推荐）
```bash
python main.py
```

#### 命令行版本
```bash
python inference_gesture.py
```

## 📁 项目结构

```
yolo_handgesture/
├── main.py                   # GUI界面版本（主程序）
├── inference_gesture.py      # 命令行版本
├── requirements.txt          # Python 3.12兼容依赖
├── setup.py                 # 自动安装脚本
├── activate_env.sh          # 虚拟环境激活脚本
├── .gitignore               # Git忽略文件
├── venv/                    # Python虚拟环境
├── yolov5/                  # YOLOv5核心代码
├── YOLOv5-Hand-Gesture.v2i.yolov5pytorch/  # 数据集
└── screenshots/             # 截图保存目录
```

## 🎯 功能特性

- ✅ 实时手势识别
- ✅ 支持4种手势：拳头、张开手掌、剪刀手、点赞
- ✅ 可调节置信度阈值
- ✅ 截图功能
- ✅ Python 3.12兼容
- ✅ 跨平台支持

## 🎮 使用说明

### GUI版本
1. 运行 `python main.py`
2. 使用滑块调节识别灵敏度
3. 点击"📸 截图"按钮保存当前画面

### 命令行版本
1. 运行 `python inference_gesture.py`
2. 使用滑块或方向键调节置信度
3. 按 's' 键截图
4. 按 'q' 键退出

## 🔧 训练模型

如果您想训练自己的模型：

```bash
cd yolov5
python train.py --data ../YOLOv5-Hand-Gesture.v2i.yolov5pytorch/data.yaml --weights yolov5s.pt --epochs 100
```

## 🐛 常见问题

### Q: 摄像头无法打开
A: 请检查摄像头权限，或尝试修改摄像头索引（0, 1, 2...）

### Q: 模型文件不存在
A: 请确保模型文件路径正确，或重新训练模型

### Q: PyQt5安装失败
A: 在macOS上可能需要先安装Qt：
```bash
brew install qt5
```

## 📝 更新日志

### v2.0 (Python 3.12兼容版本)
- ✅ 修复Python 3.12兼容性问题
- ✅ 更新依赖包版本
- ✅ 修复路径问题
- ✅ 添加自动安装脚本
- ✅ 改进错误处理

## 🤝 贡献

欢迎提交Issue和Pull Request！

## �� 许可证

MIT License 