#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLOv8 手势识别命令行版本
"""

import cv2
import torch
from pathlib import Path
from ultralytics import YOLO


def main():
    """主函数"""
    print("🚀 YOLOv8 手势识别系统")
    print("=" * 40)
    
    # 模型路径
    model_path = Path("models/yolov8n_gesture/weights/best.pt")
    
    if model_path.exists():
        model = YOLO(str(model_path))
        print(f"✅ 加载自定义模型: {model_path}")
    else:
        model = YOLO('yolov8n.pt')
        print("⚠️ 使用预训练模型，请先训练自定义模型")
    
    # 类别名称
    class_names = ['Fist', 'OpenPalm', 'PeaceSign', 'ThumbsUp']
    colors = [(0, 255, 0), (255, 0, 0), (0, 128, 255), (128, 0, 255)]
    
    # 置信度阈值
    conf_thres = 0.5
    
    # 创建窗口和滑块
    cv2.namedWindow("YOLOv8 手势识别")
    cv2.createTrackbar("Confidence", "YOLOv8 手势识别", int(conf_thres * 100), 100, lambda x: None)
    
    # 打开摄像头
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ 摄像头打开失败")
        return
    
    print("✅ 开始识别，按 'q' 退出，'s' 截图")
    
    # 创建截图目录
    save_dir = Path("screenshots")
    save_dir.mkdir(exist_ok=True)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # 获取滑块值
        conf_thres = cv2.getTrackbarPos("Confidence", "YOLOv8 手势识别") / 100
        
        # YOLOv8推理
        results = model(frame, conf=conf_thres, verbose=False)
        
        # 处理检测结果
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    # 获取坐标和置信度
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    conf = box.conf[0].cpu().numpy()
                    cls = int(box.cls[0].cpu().numpy())
                    
                    # 绘制边界框
                    if cls < len(class_names):
                        label = f"{class_names[cls]} {conf:.2f}"
                        color = colors[cls % len(colors)]
                        
                        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
                        cv2.putText(frame, label, (int(x1), int(y1) - 10),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        
        # 显示窗口
        cv2.imshow("YOLOv8 手势识别", frame)
        
        # 键盘事件
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            filename = save_dir / f'yolov8_screenshot_{cv2.getTickCount()}.jpg'
            cv2.imwrite(str(filename), frame)
            print(f"🖼️ 截图已保存：{filename}")
        elif key == 82:  # ↑键：增加阈值
            current_conf = cv2.getTrackbarPos("Confidence", "YOLOv8 手势识别")
            new_conf = min(100, current_conf + 5)
            cv2.setTrackbarPos("Confidence", "YOLOv8 手势识别", new_conf)
        elif key == 84:  # ↓键：降低阈值
            current_conf = cv2.getTrackbarPos("Confidence", "YOLOv8 手势识别")
            new_conf = max(0, current_conf - 5)
            cv2.setTrackbarPos("Confidence", "YOLOv8 手势识别", new_conf)
    
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
