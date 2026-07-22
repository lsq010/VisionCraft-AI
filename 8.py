import cv2
import numpy as np
import mediapipe as mp

# 1. 初始化 FaceMesh
mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,  # 开启虹膜检测
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# 左右眼与虹膜的关键点索引
LEFT_EYE_LANDMARKS = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246]
RIGHT_EYE_LANDMARKS = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]
LEFT_IRIS_LANDMARKS = [468, 469, 470, 471, 472]
RIGHT_IRIS_LANDMARKS = [473, 474, 475, 476, 477]

cap = cv2.VideoCapture(0)

print("正在启动摄像头，按 'q' 键退出程序...")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("无法获取摄像头画面。")
        continue

    # 镜像翻转画面，使其符合镜子习惯
    image = cv2.flip(image, 1)
    h, w, _ = image.shape

    # 转为 RGB 格式进行处理
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(image_rgb)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            
            # --- 辅助函数：将相对坐标转为像素绝对坐标 ---
            def get_pixel_pts(indices):
                pts = []
                for idx in indices:
                    lm = face_landmarks.landmark[idx]
                    pts.append((int(lm.x * w), int(lm.y * h)))
                return np.array(pts, dtype=np.int32)

            # --- 1. 绘制眼眶轮廓（红色点/线） ---
            for eye_indices in [LEFT_EYE_LANDMARKS, RIGHT_EYE_LANDMARKS]:
                pts = get_pixel_pts(eye_indices)
                # 绘制眼眶虚线/连线
                for i in range(len(pts)):
                    cv2.line(image, tuple(pts[i]), tuple(pts[(i + 1) % len(pts)]), (0, 0, 255), 1)
                # 绘制眼眶红点
                for pt in pts:
                    cv2.circle(image, tuple(pt), 1, (0, 0, 255), -1)

            # --- 2. 绘制虹膜拟合圆（蓝色圆圈）与中心/边界点（绿色点） ---
            for iris_indices in [LEFT_IRIS_LANDMARKS, RIGHT_IRIS_LANDMARKS]:
                pts = get_pixel_pts(iris_indices)
                
                # 拟合出虹膜的最小外接圆
                (cx, cy), radius = cv2.minEnclosingCircle(pts)
                center = (int(cx), int(cy))
                
                # 绘制蓝色虹膜圆圈
                cv2.circle(image, center, int(radius), (255, 0, 0), 2)
                
                # 绘制绿色虹膜关键点（圆心及上下左右4个边界点）
                for pt in pts:
                    cv2.circle(image, tuple(pt), 2, (0, 255, 0), -1)

    # 显示画面
    cv2.imshow('MediaPipe Iris - Web Style', image)
    
    # 按 q 退出
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()