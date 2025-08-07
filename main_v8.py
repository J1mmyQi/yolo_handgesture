#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLOv8 手势识别系统
基于Ultralytics YOLOv8的实时手势识别
"""

import sys
import os
import time
import cv2
import torch
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QSlider
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QImage, QPixmap
from ultralytics import YOLO


class GestureAppV8(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("YOLOv8 手势识别系统")
        self.resize(1100, 600)

        # GUI组件
        self.video_label = QLabel()
        self.video_label.setFixedSize(640, 480)

        self.result_label = QLabel("识别结果：")
        self.result_label.setFixedSize(300, 480)
        self.result_label.setStyleSheet("background-color: white; font-size: 20px; padding: 10px")

        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(50)  # 默认50%
        self.slider.valueChanged.connect(self.slider_changed)

        self.slider_label = QLabel("置信度: 0.50")

        self.screenshot_button = QPushButton('📸 截图')
        self.screenshot_button.clicked.connect(self.save_screenshot)

        # 布局
        control_layout = QHBoxLayout()
        control_layout.addWidget(self.slider)
        control_layout.addWidget(self.slider_label)
        control_layout.addWidget(self.screenshot_button)

        layout = QVBoxLayout()
        video_result_layout = QHBoxLayout()
        video_result_layout.addWidget(self.video_label)
        video_result_layout.addWidget(self.result_label)

        layout.addLayout(video_result_layout)
        layout.addLayout(control_layout)
        self.setLayout(layout)

        # 初始化
        self.save_dir = Path("screenshots")
        self.save_dir.mkdir(exist_ok=True)

        # YOLOv8模型
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"使用设备: {self.device}")
        
        # 模型路径 - 需要训练好的YOLOv8模型
        model_path = Path("models/yolov8n_gesture.pt")
        
        if model_path.exists():
            self.model = YOLO(str(model_path))
            print(f"✅ 加载自定义模型: {model_path}")
        else:
            # 如果没有自定义模型，使用预训练模型进行演示
            self.model = YOLO('yolov8n.pt')
            print("⚠️ 使用预训练模型，请训练自定义手势模型")
        
        self.class_names = ['Fist', 'OpenPalm', 'PeaceSign', 'ThumbsUp']
        self.colors = [(0, 255, 0), (255, 0, 0), (0, 128, 255), (128, 0, 255)]
        self.conf_thres = 0.5

        # 摄像头
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            print("❌ 摄像头打开失败")
            return

        # 定时器
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)  # 30ms = ~33fps

    def slider_changed(self, value):
        self.conf_thres = value / 100
        self.slider_label.setText(f"置信度: {self.conf_thres:.2f}")

    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return
        
        self.frame = frame.copy()

        # YOLOv8推理
        results = self.model(frame, conf=self.conf_thres, verbose=False)
        
        result_text = "识别结果：\n"
        
        # 处理检测结果
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    # 获取坐标
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    conf = box.conf[0].cpu().numpy()
                    cls = int(box.cls[0].cpu().numpy())
                    
                    # 绘制边界框
                    if cls < len(self.class_names):
                        label = f"{self.class_names[cls]} {conf:.2f}"
                        color = self.colors[cls % len(self.colors)]
                        
                        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
                        cv2.putText(frame, label, (int(x1), int(y1) - 10),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
                        result_text += label + "\n"

        self.result_label.setText(result_text)
        
        # 转换为Qt图像
        rgb_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_image.shape
        bytes_per_line = ch * w
        qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
        self.video_label.setPixmap(QPixmap.fromImage(qt_image))

    def save_screenshot(self):
        save_path = self.save_dir / f'screenshot_{int(time.time())}.jpg'
        cv2.imwrite(str(save_path), self.frame)
        print(f"✅ 截图保存成功: {save_path}")

    def closeEvent(self, event):
        self.cap.release()
        cv2.destroyAllWindows()
        event.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = GestureAppV8()
    win.show()
    sys.exit(app.exec_())
