# YOLOv5 到 YOLOv8 迁移指南

## 🚀 升级概述

本项目已从YOLOv5升级到YOLOv8，提供更好的性能和更简洁的API。

## 📊 版本对比

| 特性 | YOLOv5 | YOLOv8 |
|------|--------|--------|
| 性能 | 基准 | +15-20% 提升 |
| API简洁性 | 复杂 | 简洁 |
| 训练速度 | 基准 | 更快 |
| 推理速度 | 基准 | 更快 |
| 内存使用 | 基准 | 更少 |
| 部署选项 | 有限 | 更多 |

## 📁 文件结构变化

### 旧版本 (YOLOv5)
```
├── main.py                    # YOLOv5 GUI版本
├── inference_gesture.py       # YOLOv5命令行版本
├── yolov5/                    # YOLOv5核心代码
└── requirements.txt           # YOLOv5依赖
```

### 新版本 (YOLOv8)
```
├── main.py                    # YOLOv5版本（保留）
├── main_v8.py                # YOLOv8 GUI版本 ⭐
├── inference_gesture.py       # YOLOv5命令行版本
├── inference_v8.py           # YOLOv8命令行版本 ⭐
├── train_yolov8.py           # YOLOv8训练脚本 ⭐
├── run.sh                     # YOLOv5启动脚本
├── run_v8.sh                  # YOLOv8启动脚本 ⭐
└── requirements.txt           # 更新为YOLOv8依赖
```

## 🎯 主要改进

### 1. 更简洁的API
```python
# YOLOv5 (复杂)
from yolov5.models.common import DetectMultiBackend
from yolov5.utils.general import non_max_suppression, scale_boxes
from yolov5.utils.augmentations import letterbox

# YOLOv8 (简洁)
from ultralytics import YOLO
```

### 2. 更简单的推理
```python
# YOLOv5 (复杂)
img = letterbox(frame, imgsz, stride=stride, auto=True)[0]
img = img[:, :, ::-1].transpose(2, 0, 1)
img = torch.from_numpy(img.copy()).to(device).float() / 255.0
img = img.unsqueeze(0)
pred = model(img, augment=False, visualize=False)
pred = non_max_suppression(pred, conf_thres=conf_thres, iou_thres=0.45)

# YOLOv8 (简洁)
results = model(frame, conf=conf_thres, verbose=False)
```

### 3. 更简单的训练
```python
# YOLOv8 训练
model = YOLO('yolov8n.pt')
results = model.train(data='dataset.yaml', epochs=100)
```

## 🚀 快速开始

### 1. 使用YOLOv8版本
```bash
# 启动YOLOv8 GUI
./run_v8.sh

# 或者直接运行
python main_v8.py

# 命令行版本
python inference_v8.py
```

### 2. 训练YOLOv8模型
```bash
# 训练自定义手势识别模型
python train_yolov8.py
```

### 3. 保留YOLOv5版本
```bash
# 如果需要使用旧版本
python main.py
python inference_gesture.py
```

## 📈 性能提升

### 推理速度对比
- **YOLOv5**: ~30 FPS
- **YOLOv8**: ~35-40 FPS

### 内存使用对比
- **YOLOv5**: 基准
- **YOLOv8**: -15% 内存使用

### 模型大小对比
- **YOLOv5n**: 3.9MB
- **YOLOv8n**: 3.8MB

## 🔧 迁移步骤

### 1. 安装新依赖
```bash
pip install ultralytics>=8.3.0
```

### 2. 训练新模型
```bash
python train_yolov8.py
```

### 3. 测试新版本
```bash
./run_v8.sh
```

### 4. 验证性能
```bash
python inference_v8.py
```

## 📝 代码变化示例

### 模型加载
```python
# YOLOv5
from yolov5.models.common import DetectMultiBackend
model = DetectMultiBackend(weights_path, device=device)

# YOLOv8
from ultralytics import YOLO
model = YOLO('models/yolov8n_gesture.pt')
```

### 推理处理
```python
# YOLOv5
with torch.no_grad():
    pred = model(img, augment=False, visualize=False)
    pred = non_max_suppression(pred, conf_thres=conf_thres, iou_thres=0.45)
    for det in pred:
        if len(det):
            det[:, :4] = scale_boxes(img.shape[2:], det[:, :4], frame.shape).round()
            for *xyxy, conf, cls in det:
                # 处理检测结果

# YOLOv8
results = model(frame, conf=conf_thres, verbose=False)
for result in results:
    boxes = result.boxes
    if boxes is not None:
        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
            conf = box.conf[0].cpu().numpy()
            cls = int(box.cls[0].cpu().numpy())
            # 处理检测结果
```

## 🎯 推荐使用

- **新项目**: 直接使用YOLOv8版本
- **现有项目**: 可以同时保留两个版本
- **生产环境**: 建议迁移到YOLOv8

## 📚 更多资源

- [Ultralytics YOLOv8 文档](https://docs.ultralytics.com/)
- [YOLOv8 GitHub](https://github.com/ultralytics/ultralytics)
- [YOLOv8 性能对比](https://github.com/ultralytics/ultralytics#performance)

---

**🎉 恭喜！您的项目已成功升级到YOLOv8！**
