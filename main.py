"""
视觉AI工作室
基于 MediaPipe + PySide6 的多模型可视化界面

UI 由 comp.py (从 comp.ui 编译) 提供，主逻辑在本文件。
运行: 在 D:\\Desk\\mediapipe\\test 目录下使用 v1 虚拟环境
      D:\\Desk\\mediapipe\\v1\\Scripts\\python.exe main.py
"""
import os
import sys
import time
import cv2
import numpy as np
import mediapipe as mp
from PySide6 import QtCore, QtGui, QtWidgets
from comp import Ui_VisionAIStudio


HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- 工具：把 BGR numpy 帧贴到 QLabel ----------

def numpy_to_qpixmap(frame_bgr, label: QtWidgets.QLabel) -> None:
    """把 BGR ndarray 按 QLabel 当前尺寸保持比例绘制"""
    if frame_bgr is None or frame_bgr.size == 0:
        return
    rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
    h, w, ch = rgb.shape
    bytes_per_line = ch * w
    qimg = QtGui.QImage(
        rgb.data, w, h, bytes_per_line, QtGui.QImage.Format.Format_RGB888
    ).copy()
    pix = QtGui.QPixmap.fromImage(qimg)
    label.setPixmap(
        pix.scaled(
            label.size(),
            QtCore.Qt.AspectRatioMode.KeepAspectRatio,
            QtCore.Qt.TransformationMode.SmoothTransformation,
        )
    )


# ---------- 主窗口 ----------

class VisionAIStudio(QtWidgets.QWidget, Ui_VisionAIStudio):
    MODEL_NAMES = {
        "btnFaceDet":    "人脸检测",
        "btnFaceMesh":   "面部网络",
        "btnHolistic":   "整体",
        "btnPose":       "媒体管道",
        "btnHand":       "手",
        "btnSeg":        "分割",
        "btnIris":       "瞳孔",
        "btnObjectron":  "3D物体检测",
    }

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # 摄像头
        self.cap = None
        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self._on_tick)

        # 当前激活的模型（按钮 objectName -> model key）
        self.current_model = None
        self.objects_count = 0
        self.model_status = "正常"
        self.fps = 0.0
        self._frame_counter = 0
        self._fps_t0 = time.time()

        # mediapipe 模块句柄
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        self.mp_hands = mp.solutions.hands
        self.mp_face_mesh = mp.solutions.face_mesh
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_holistic = mp.solutions.holistic
        self.mp_selfie_segmentation = mp.solutions.selfie_segmentation
        self.mp_pose = mp.solutions.pose
        self.mp_objectron = mp.solutions.objectron

        # 八个模型实例（懒加载：首次点击时再创建）
        self.models = {}

        # 截图：保存最新一帧 / 冻结帧
        self.last_frame = None
        self.frozen_frame = None
        self.is_frozen = False

        # 信号
        self.btnOpenCam.clicked.connect(self.open_camera)
        self.btnCloseCam.clicked.connect(self.close_camera)
        self.btnCapture.clicked.connect(self.capture_frame)
        self.btnSave.clicked.connect(self.save_frame)
        for btn_name in self.MODEL_NAMES:
            btn = getattr(self, btn_name)
            btn.clicked.connect(lambda _checked=False, name=btn_name: self.set_model(name))
            # 取消选中也要清掉 current_model
            btn.toggled.connect(self._on_model_toggled)

        # 显示版本号
        self.lblVersionVal.setText(f"v{mp.__version__}")

        # 初始状态
        self._update_status_bar()
        self._set_btn_close_cam_disabled(True)
        self.btnCapture.setEnabled(False)
        self.btnSave.setEnabled(False)

    # ---------- 模型懒加载 ----------

    def _ensure_model(self, key: str):
        if key in self.models:
            return self.models[key]
        if key == "btnFaceDet":
            self.models[key] = self.mp_face_detection.FaceDetection(
                model_selection=0, min_detection_confidence=0.5
            )
        elif key == "btnFaceMesh":
            self.models[key] = self.mp_face_mesh.FaceMesh(
                max_num_faces=1,
                refine_landmarks=True,
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5,
            )
        elif key == "btnHolistic":
            self.models[key] = self.mp_holistic.Holistic(
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5,
            )
        elif key == "btnPose":
            self.models[key] = self.mp_pose.Pose(
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5,
            )
        elif key == "btnHand":
            self.models[key] = self.mp_hands.Hands(
                model_complexity=0,
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5,
            )
        elif key == "btnSeg":
            self.models[key] = self.mp_selfie_segmentation.SelfieSegmentation(
                model_selection=1
            )
        elif key == "btnIris":
            self.models[key] = self.mp_face_mesh.FaceMesh(
                max_num_faces=1,
                refine_landmarks=True,
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5,
            )
        elif key == "btnObjectron":
            self.models[key] = self.mp_objectron.Objectron(
                static_image_mode=False,
                max_num_objects=5,
                min_detection_confidence=0.5,
                min_tracking_confidence=0.99,
                model_name="Shoe",
            )
        return self.models[key]

    # ---------- 摄像头控制 ----------

    def open_camera(self):
        if self.cap is not None and self.cap.isOpened():
            return
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            QtWidgets.QMessageBox.warning(self, "摄像头", "无法打开摄像头（索引 0）")
            self.cap = None
            return
        self.timer.start(33)  # ~30 fps
        self._set_btn_open_cam_active(True)
        self._set_btn_close_cam_disabled(False)
        self.btnCapture.setEnabled(True)
        self.btnSave.setEnabled(False)
        self.lblStatusDot.setText("●")
        self.lblStatusDot.setStyleSheet("color:#22c55e;font-size:20px;font-weight:700;background:transparent;")

    def close_camera(self):
        self.timer.stop()
        if self.cap is not None:
            self.cap.release()
        self.cap = None
        self.lblVideo.clear()
        self.lblVideo.setText("摄像头未开启")
        self._set_btn_open_cam_active(False)
        self._set_btn_close_cam_disabled(True)
        self.btnCapture.setEnabled(False)
        self.btnSave.setEnabled(False)
        self.last_frame = None
        self.frozen_frame = None
        self.is_frozen = False
        self.fps = 0.0
        self._update_status_bar()
        self.lblStatusDot.setText("○")
        self.lblStatusDot.setStyleSheet("color:#9ca3af;font-size:20px;font-weight:700;background:transparent;")

    def capture_frame(self):
        """截图/继续 切换：未冻结时冻结画面，冻结时恢复预览"""
        if self.is_frozen:
            self.resume_capture()
            return
        if self.last_frame is None:
            QtWidgets.QMessageBox.warning(self, "截图", "请先打开摄像头并等待画面出现")
            return
        self.is_frozen = True
        self.frozen_frame = self.last_frame.copy()
        numpy_to_qpixmap(self.frozen_frame, self.lblVideo)
        self.btnCapture.setText("继续")
        self.btnCapture.setToolTip("取消保存并恢复摄像头预览")
        self.btnSave.setEnabled(True)

    def save_frame(self):
        """弹出文件对话框，让用户选择位置保存当前冻结帧"""
        if self.frozen_frame is None:
            QtWidgets.QMessageBox.warning(self, "保存", "请先点击“截图”冻结画面")
            return
        snap_dir = os.path.join(HERE, "screenshots")
        os.makedirs(snap_dir, exist_ok=True)
        default_name = os.path.join(snap_dir, f"snapshot_{time.strftime('%Y%m%d_%H%M%S')}.png")
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "保存截图",
            default_name,
            "PNG 图片 (*.png);;JPEG 图片 (*.jpg *.jpeg);;所有文件 (*.*)",
        )
        if not path:
            # 用户取消，不恢复，继续等待决定
            return
        try:
            ok = cv2.imwrite(path, self.frozen_frame)
        except Exception as exc:  # noqa: BLE001
            QtWidgets.QMessageBox.warning(self, "保存失败", f"无法保存图片：\n{exc}")
            return
        if ok:
            QtWidgets.QMessageBox.information(self, "保存成功", f"已保存到：\n{path}")
            self.resume_capture()
        else:
            QtWidgets.QMessageBox.warning(self, "保存失败", f"无法写入文件：\n{path}")

    def resume_capture(self):
        """恢复摄像头预览"""
        self.is_frozen = False
        self.frozen_frame = None
        self.btnCapture.setText("截图")
        self.btnCapture.setToolTip("")
        self.btnSave.setEnabled(False)

    def _set_btn_open_cam_active(self, active: bool):
        btn = self.btnOpenCam
        if active:
            btn.setStyleSheet(
                "QPushButton{background:#10b981;border:1px solid #10b981;color:#ffffff;font-weight:600;border-radius:8px;}"
                "QPushButton:hover{background:#059669;border-color:#059669;}"
            )
            btn.setText("● 打开摄像头（运行中）")
        else:
            btn.setStyleSheet(
                "QPushButton{background:#ffffff;border:1px solid #d1d5db;border-radius:8px;padding:6px 10px;color:#1f2937;font-size:12px;text-align:left;}"
                "QPushButton:hover{background:#f3f4f6;border-color:#9ca3af;}"
            )
            btn.setText("○ 打开摄像头")

    def _set_btn_close_cam_disabled(self, disabled: bool):
        btn = self.btnCloseCam
        if disabled:
            btn.setStyleSheet(
                "QPushButton{background:#f3f4f6;color:#9ca3af;border:1px solid #e5e7eb;border-radius:8px;padding:6px 10px;font-size:12px;text-align:left;}"
            )
            btn.setText("✕ 关闭摄像头（已禁用）")
        else:
            btn.setStyleSheet(
                "QPushButton{background:#ffffff;border:1px solid #d1d5db;border-radius:8px;padding:6px 10px;color:#1f2937;font-size:12px;text-align:left;}"
                "QPushButton:hover{background:#fee2e2;border-color:#fca5a5;color:#b91c1c;}"
            )
            btn.setText("✕ 关闭摄像头")

    # ---------- 模型切换 ----------

    def _on_model_toggled(self, checked: bool):
        if not checked:
            sender = self.sender()
            # 取消选中时，只有当 sender 是当前模型才清空
            if sender is not None and sender.objectName() == self.current_model:
                self.current_model = None
                self.model_status = "-"
                self.objects_count = 0
                self._update_status_bar()

    def set_model(self, btn_name: str):
        if self.current_model == btn_name:
            # 已经被选中了，不重复触发
            return
        self.current_model = btn_name
        self.model_status = "正常"
        self.objects_count = 0
        # 懒加载（首次可能耗时，但只一次）
        try:
            self._ensure_model(btn_name)
        except Exception as exc:  # noqa: BLE001
            self.model_status = f"错误：{exc}"
        self._update_status_bar()

    # ---------- 主循环 ----------

    def _on_tick(self):
        if self.is_frozen:
            # 冻结期间不读取新帧，保持当前画面
            return
        if self.cap is None or not self.cap.isOpened():
            return
        ok, frame = self.cap.read()
        if not ok:
            return
        frame = cv2.flip(frame, 1)  # 镜像，更自然

        # 计数 / FPS
        self._frame_counter += 1
        now = time.time()
        if now - self._fps_t0 >= 1.0:
            self.fps = self._frame_counter / (now - self._fps_t0)
            self._frame_counter = 0
            self._fps_t0 = now

        # 模型处理
        if self.current_model is not None:
            try:
                frame = self._apply_model(frame, self.current_model)
            except Exception as exc:  # noqa: BLE001
                self.model_status = f"错误：{exc}"

        # 保存最新帧（供截图使用）
        self.last_frame = frame.copy()

        # 显示
        numpy_to_qpixmap(frame, self.lblVideo)
        self._update_status_bar()

    # ---------- 各模型处理 ----------

    def _apply_model(self, frame: np.ndarray, key: str) -> np.ndarray:
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb.flags.writeable = False

        if key == "btnFaceDet":
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 0
            if res.detections:
                self.objects_count = len(res.detections)
                for det in res.detections:
                    self.mp_drawing.draw_detection(frame, det)

        elif key == "btnFaceMesh":
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 0
            if res.multi_face_landmarks:
                self.objects_count = len(res.multi_face_landmarks)
                for fl in res.multi_face_landmarks:
                    self.mp_drawing.draw_landmarks(
                        frame, fl,
                        self.mp_face_mesh.FACEMESH_TESSELATION,
                        None,
                        self.mp_drawing_styles.get_default_face_mesh_tesselation_style(),
                    )
                    self.mp_drawing.draw_landmarks(
                        frame, fl,
                        self.mp_face_mesh.FACEMESH_CONTOURS,
                        None,
                        self.mp_drawing_styles.get_default_face_mesh_contours_style(),
                    )
                    self.mp_drawing.draw_landmarks(
                        frame, fl,
                        self.mp_face_mesh.FACEMESH_IRISES,
                        None,
                        self.mp_drawing_styles.get_default_face_mesh_iris_connections_style(),
                    )

        elif key == "btnHolistic":
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 0
            if res.face_landmarks:
                self.objects_count += 1
                self.mp_drawing.draw_landmarks(
                    frame, res.face_landmarks,
                    self.mp_holistic.FACEMESH_CONTOURS,
                    None,
                    self.mp_drawing_styles.get_default_face_mesh_contours_style(),
                )
            if res.pose_landmarks:
                self.objects_count += 1
                self.mp_drawing.draw_landmarks(
                    frame, res.pose_landmarks,
                    self.mp_holistic.POSE_CONNECTIONS,
                    self.mp_drawing_styles.get_default_pose_landmarks_style(),
                )
            if res.left_hand_landmarks:
                self.objects_count += 1
                self.mp_drawing.draw_landmarks(
                    frame, res.left_hand_landmarks,
                    self.mp_holistic.HAND_CONNECTIONS,
                    self.mp_drawing_styles.get_default_hand_landmarks_style(),
                )
            if res.right_hand_landmarks:
                self.objects_count += 1
                self.mp_drawing.draw_landmarks(
                    frame, res.right_hand_landmarks,
                    self.mp_holistic.HAND_CONNECTIONS,
                    self.mp_drawing_styles.get_default_hand_landmarks_style(),
                )

        elif key == "btnPose":
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 0
            if res.pose_landmarks:
                self.objects_count = 1
                self.mp_drawing.draw_landmarks(
                    frame, res.pose_landmarks,
                    self.mp_pose.POSE_CONNECTIONS,
                    self.mp_drawing_styles.get_default_pose_landmarks_style(),
                )

        elif key == "btnHand":
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 0
            if res.multi_hand_landmarks:
                self.objects_count = len(res.multi_hand_landmarks)
                for hl in res.multi_hand_landmarks:
                    self.mp_drawing.draw_landmarks(
                        frame, hl,
                        self.mp_hands.HAND_CONNECTIONS,
                        self.mp_drawing_styles.get_default_hand_landmarks_style(),
                        self.mp_drawing_styles.get_default_hand_connections_style(),
                    )

        elif key == "btnSeg":
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 1 if res.segmentation_mask is not None else 0
            condition = np.stack((res.segmentation_mask,) * 3, axis=-1) > 0.1
            bg = np.zeros(frame.shape, dtype=np.uint8)
            bg[:] = (192, 192, 192)  # 灰色背景
            frame = np.where(condition, frame, bg)

        elif key == "btnIris":
            # 复用 FaceMesh，refine_landmarks=True 才会输出虹膜
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 0
            if res.multi_face_landmarks:
                self.objects_count = len(res.multi_face_landmarks)
                h, w, _ = frame.shape
                LEFT_EYE = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246]
                RIGHT_EYE = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]
                LEFT_IRIS = [468, 469, 470, 471, 472]
                RIGHT_IRIS = [473, 474, 475, 476, 477]
                for fl in res.multi_face_landmarks:
                    def pts(idxs):
                        return np.array(
                            [(int(fl.landmark[i].x * w), int(fl.landmark[i].y * h)) for i in idxs],
                            dtype=np.int32,
                        )

                    # 眼眶红点 + 红色连线
                    for eye_idx in (LEFT_EYE, RIGHT_EYE):
                        p = pts(eye_idx)
                        for i in range(len(p)):
                            cv2.line(frame, tuple(p[i]), tuple(p[(i + 1) % len(p)]), (0, 0, 255), 1)
                        for pt in p:
                            cv2.circle(frame, tuple(pt), 1, (0, 0, 255), -1)
                    # 虹膜蓝圈 + 绿点
                    for iris_idx in (LEFT_IRIS, RIGHT_IRIS):
                        p = pts(iris_idx)
                        (cx, cy), radius = cv2.minEnclosingCircle(p)
                        center = (int(cx), int(cy))
                        cv2.circle(frame, center, int(radius), (255, 0, 0), 2)
                        for pt in p:
                            cv2.circle(frame, tuple(pt), 2, (0, 255, 0), -1)

        elif key == "btnObjectron":
            model = self._ensure_model(key)
            res = model.process(rgb)
            self.objects_count = 0
            if res.detected_objects:
                self.objects_count = len(res.detected_objects)
                for obj in res.detected_objects:
                    self.mp_drawing.draw_landmarks(
                        frame, obj.landmarks_2d, self.mp_objectron.BOX_CONNECTIONS
                    )
                    self.mp_drawing.draw_axis(frame, obj.rotation, obj.translation)

        return frame

    # ---------- 状态栏 ----------

    def _update_status_bar(self):
        cam_state = "已禁用"
        if self.cap and self.cap.isOpened():
            w = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            h = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            cam_state = f"{w}x{h}"
        self.lblStatus.setText(
            f"摄像头：{cam_state}  |  帧率：{self.fps:.1f}"
        )

    # ---------- 关闭事件 ----------

    def closeEvent(self, event: QtGui.QCloseEvent):
        try:
            self.close_camera()
        finally:
            for m in self.models.values():
                try:
                    m.close()
                except Exception:
                    pass
            super().closeEvent(event)


# ---------- 入口 ----------

def main():
    # 在 Windows 上 cv2 默认 GUI 后端走 Qt，避免和 PySide6 冲突
    try:
        cv2.setNumThreads(0)
    except Exception:
        pass
    app = QtWidgets.QApplication(sys.argv)
    win = VisionAIStudio()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
