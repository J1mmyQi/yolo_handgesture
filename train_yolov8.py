#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLOv8 手势识别模型训练脚本
"""

import os
import sys
from pathlib import Path
from ultralytics import YOLO


def create_dataset_yaml():
    """创建数据集配置文件"""
    dataset_yaml = """
# YOLOv8 手势识别数据集配置
path: ../YOLOv5-Hand-Gesture.v2i.yolov5pytorch  # 数据集根目录
train: train/images  # 训练图像路径
val: valid/images    # 验证图像路径
test: test/images    # 测试图像路径

# 类别数量和名称
nc: 4  # 类别数量
names: ['Fist', 'OpenPalm', 'PeaceSign', 'ThumbsUp']  # 类别名称
"""
    
    # 创建models目录
    models_dir = Path("models")
    models_dir.mkdir(exist_ok=True)
    
    # 保存数据集配置文件
    yaml_path = models_dir / "gesture_dataset.yaml"
    with open(yaml_path, 'w', encoding='utf-8') as f:
        f.write(dataset_yaml.strip())
    
    print(f"✅ 数据集配置文件已创建: {yaml_path}")
    return yaml_path


def train_model():
    """训练YOLOv8模型"""
    print("🚀 开始训练YOLOv8手势识别模型...")
    
    # 创建数据集配置
    dataset_yaml = create_dataset_yaml()
    
    # 创建模型目录
    models_dir = Path("models")
    models_dir.mkdir(exist_ok=True)
    
    # 初始化YOLOv8模型
    model = YOLO('yolov8n.pt')  # 使用YOLOv8n作为基础模型
    
    # 训练参数
    train_args = {
        'data': str(dataset_yaml),
        'epochs': 100,
        'imgsz': 640,
        'batch': 16,
        'device': 'auto',  # 自动选择设备
        'workers': 4,
        'patience': 50,
        'save': True,
        'save_period': 10,
        'cache': False,
        'name': 'yolov8n_gesture',
        'project': 'models',
        'exist_ok': True,
        'pretrained': True,
        'optimizer': 'auto',
        'verbose': True,
        'seed': 42,
        'deterministic': True,
        'single_cls': False,
        'rect': False,
        'cos_lr': False,
        'close_mosaic': 10,
        'resume': False,
        'amp': True,
        'fraction': 1.0,
        'profile': False,
        'overlap_mask': True,
        'mask_ratio': 4,
        'dropout': 0.0,
        'val': True,
        'plots': True
    }
    
    try:
        # 开始训练
        results = model.train(**train_args)
        
        print("✅ 训练完成！")
        print(f"📁 模型保存在: {models_dir}")
        
        # 验证模型
        print("🔍 验证模型性能...")
        metrics = model.val()
        print(f"mAP50: {metrics.box.map50:.3f}")
        print(f"mAP50-95: {metrics.box.map:.3f}")
        
        return True
        
    except Exception as e:
        print(f"❌ 训练失败: {e}")
        return False


def export_model():
    """导出模型为不同格式"""
    print("📦 导出模型...")
    
    model_path = Path("models/yolov8n_gesture/weights/best.pt")
    if not model_path.exists():
        print("❌ 模型文件不存在，请先训练模型")
        return False
    
    model = YOLO(str(model_path))
    
    # 导出为不同格式
    export_formats = ['onnx', 'torchscript', 'tflite']
    
    for fmt in export_formats:
        try:
            model.export(format=fmt)
            print(f"✅ 导出 {fmt.upper()} 格式成功")
        except Exception as e:
            print(f"❌ 导出 {fmt.upper()} 格式失败: {e}")
    
    return True


if __name__ == "__main__":
    print("🎯 YOLOv8 手势识别模型训练")
    print("=" * 50)
    
    # 检查数据集
    dataset_path = Path("YOLOv5-Hand-Gesture.v2i.yolov5pytorch")
    if not dataset_path.exists():
        print("❌ 数据集不存在，请确保数据集在正确位置")
        sys.exit(1)
    
    print(f"✅ 找到数据集: {dataset_path}")
    
    # 训练模型
    if train_model():
        # 导出模型
        export_model()
        print("\n🎉 训练和导出完成！")
        print("📝 使用方法:")
        print("  - 运行GUI: python main_v8.py")
        print("  - 模型路径: models/yolov8n_gesture/weights/best.pt")
    else:
        print("❌ 训练失败")
