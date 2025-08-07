import sys
import os
import time
import cv2
import torch
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QSlider
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QImage, QPixmap

YOLOV5_PATH = "yolov5"
sys.path.append(YOLOV5_PATH)

from yolov5.models.common import DetectMultiBackend
from yolov5.utils.general import non_max_suppression, scale_boxes
from yolov5.utils.augmentations import letterbox
from yolov5.utils.torch_utils import select_device


class GestureApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("手势识别系统")
        self.resize(1100, 600)

        self.video_label = QLabel()
        self.video_label.setFixedSize(640, 480)

        self.result_label = QLabel("识别结果：")
        self.result_label.setFixedSize(300, 480)
        self.result_label.setStyleSheet("background-color: white; font-size: 20px; padding: 10px")

        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(20)
        self.slider.valueChanged.connect(self.slider_changed)

        self.slider_label = QLabel("缓冲值: 0.20")

        self.screenshot_button = QPushButton('📸 截图')
        self.screenshot_button.clicked.connect(self.save_screenshot)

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

        self.save_dir = Path("screenshots")
        self.save_dir.mkdir(exist_ok=True)

        self.device = select_device('')
        weights = Path("yolov5/runs/train/gesture_yolov5s_clean3/weights/best.pt")
        self.model = DetectMultiBackend(weights, device=self.device)
        self.model.eval()
        self.stride = self.model.stride
        self.imgsz = 640
        self.class_names = ['Fist', 'OpenPalm', 'PeaceSign', 'ThumbsUp']
        self.colors = [(0, 255, 0), (255, 0, 0), (0, 128, 255), (128, 0, 255)]
        self.conf_thres = 0.5

        self.cap = cv2.VideoCapture(0)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def slider_changed(self, value):
        self.conf_thres = value / 100
        self.slider_label.setText(f"缓冲值: {self.conf_thres:.2f}")

    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return
        self.frame = frame.copy()

        img = letterbox(frame, self.imgsz, stride=self.stride, auto=True)[0]
        img = img[:, :, ::-1].transpose(2, 0, 1)
        img = torch.from_numpy(img.copy()).to(self.device).float() / 255.0
        img = img.unsqueeze(0)

        with torch.no_grad():
            pred = self.model(img, augment=False, visualize=False)
            pred = non_max_suppression(pred, conf_thres=self.conf_thres, iou_thres=0.45)

        result_text = "识别结果：\n"
        for det in pred:
            if len(det):
                det[:, :4] = scale_boxes(img.shape[2:], det[:, :4], frame.shape).round()
                for *xyxy, conf, cls in det:
                    cls = int(cls)
                    label = f"{self.class_names[cls]} {conf:.2f}"
                    color = self.colors[cls % len(self.colors)]
                    cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])), color, 2)
                    cv2.putText(frame, label, (int(xyxy[0]), int(xyxy[1]) - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
                    result_text += label + "\n"

        self.result_label.setText(result_text)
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
    win = GestureApp()
    win.show()
    sys.exit(app.exec_())
