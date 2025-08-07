#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试所有导入是否正常工作
"""

def test_imports():
    """测试所有必要的导入"""
    try:
        import sys
        import os
        import time
        import cv2
        import torch
        from pathlib import Path
        from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QSlider
        from PyQt5.QtCore import Qt, QTimer
        from PyQt5.QtGui import QImage, QPixmap
        
        print("✅ 基础导入成功")
        
        # 测试YOLOv5导入
        YOLOV5_PATH = "yolov5"
        sys.path.append(YOLOV5_PATH)
        
        from yolov5.models.common import DetectMultiBackend
        from yolov5.utils.general import non_max_suppression, scale_boxes
        from yolov5.utils.augmentations import letterbox
        from yolov5.utils.torch_utils import select_device
        
        print("✅ YOLOv5导入成功")
        print("✅ 所有导入测试通过！")
        return True
        
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 其他错误: {e}")
        return False

if __name__ == "__main__":
    test_imports()
