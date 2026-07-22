# 视觉AI工作室 · VisionCraft-AI

> 基于 **MediaPipe 0.10.21 + PySide6** 的实时多模型摄像头可视化界面。
> 把多个独立的 MediaPipe 示例脚本统一集成到一个图形界面中，运行时一键切换模型、实时显示画面与检测结果。

🔗 项目地址：https://github.com/lsq010/VisionCraft-AI
## 📺 效果演示
![VisionCraft-AI 演示](docs/VisionCraft-AI.gif)

---

## 功能特性

- 🎥 **单路摄像头**：打开/关闭摄像头，画面实时镜像显示
- 🔀 **8 个 AI 模型一键切换**：人脸检测、面部网络、整体、媒体管道（姿态）、手部、分割、瞳孔、3D 物体检测
- ⚡ **模型懒加载**：首次点击时才创建对应 MediaPipe 实例，切换模型不重启摄像头
- 📊 **状态栏**：实时显示摄像头分辨率与 FPS
- 📸 **截图 + 保存分离**：
  - **截图**：一键冻结当前画面（含检测标注），摄像头暂停
  - **保存**：弹文件对话框让用户自选路径与格式（PNG/JPEG）保存
  - **继续**：不保存时点击“继续”恢复摄像头预览
- 🖥️ **图形界面**：PySide6（Qt）实现，布局清晰，中文界面

---

## 界面结构

```
┌─────────────────────────────┬──────────────────┐
│  视觉AI工作室               │  控制面板         │
│                             │  ┌ 摄像头控制 ──┐ │
│   [ 摄像头画面实时显示区 ]   │  │ 打开摄像头   │ │
│                             │  │ 关闭摄像头   │ │
│                             │  └─────────────┘ │
│                             │  ┌ AI模型 ──────┐ │
│                             │  │ [人脸检测]...│ │
│                             │  └─────────────┘ │
│                             │  ┌ 框架设置 ────┐ │
│                             │  │ MediaPipe版本│ │
│                             │  └─────────────┘ │
├─────────────────────────────┴──────────────────┤
│  摄像头：1280x720  |  帧率：28.5                  │
└──────────────────────────────────────────────────┘
```

---

## 项目结构

```
VisionCraft-AI/
├── comp.ui          # Qt Designer 界面布局源文件
├── comp.py          # 由 comp.ui 编译生成（pyside6-uic，勿手改）
├── main.py          # 主程序：UI 加载、摄像头控制、8 个模型切换
├── run.bat          # 作者本机一键启动脚本（依赖本地 venv，见下方说明）
├── 1.py ~ 8.py      # MediaPipe 官方示例脚本（独立可运行，作为参考）
├── requirements.txt # Python 依赖
├── .gitignore
├── docs/            # 演示资源
│   └── VisionCraft-AI.gif  # 程序运行效果演示动图
├── screenshots/     # 截图默认保存目录（运行时生成，已忽略；用户保存时可改路径）
└── README.md
```

> **UI 来源**：`main.py` 通过 `from comp import Ui_VisionAIStudio` 加载界面。
> 若修改了 `comp.ui`，需重新生成：
> ```bash
> pyside6-uic comp.ui -o comp.py
> ```

---

## 环境要求

- Python 3.10+
- 本机有可用的摄像头（内置或 USB 外接）
- Windows / macOS / Linux 均可（PySide6 跨平台）

---

## 安装与运行

### 1. 克隆仓库

```bash
git clone https://github.com/lsq010/VisionCraft-AI.git
cd VisionCraft-AI
```

### 2. 创建虚拟环境并安装依赖

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. 启动

```bash
python main.py
```

> 说明：`run.bat` 是作者在本机使用的便捷脚本（硬编码调用本地 `v1` 虚拟环境路径），
> 对克隆后的其他用户**不适用**，请使用上面的 `python main.py` 方式运行。

---

## 模型功能对照

| 按钮 | 对应脚本 | MediaPipe 任务 |
|------|----------|---------------|
| 👤 人脸检测 | 3.py | `solutions.face_detection` |
| ◉ 面部网络 | 2.py | `solutions.face_mesh`（468 关键点） |
| ⌘ 整体 | 4.py | `solutions.holistic`（脸 / 姿态 / 双手） |
| ▤ 媒体管道 | 6.py | `solutions.pose`（33 个姿态关键点） |
| ✋ 手 | 1.py | `solutions.hands`（双手 21 关键点） |
| ◐ 分割 | 5.py | `solutions.selfie_segmentation` |
| ◉ 瞳孔 | 8.py | `face_mesh + refine_landmarks` 绘制虹膜 |
| ▣ 3D 物体检测 | 7.py | `solutions.objectron`（Shoe 模型 + 3D 坐标轴） |

> 8 个模型按钮**互斥**（autoExclusive），同时只能激活一个；再次点击会取消选择。

---

## 使用流程

1. 启动程序后，先点 **打开摄像头**，等待画面显示在左侧区域。
2. 在右侧 **AI模型** 网格中点击任意模型按钮，画面会叠加对应检测效果。
3. 想保存画面时，先点击 **截图**，画面会冻结、摄像头暂停；此时可选择：
   - 点击 **保存**：在弹出的文件对话框中选择本地路径与格式（PNG/JPEG）保存；
   - 点击 **继续**：不保存，摄像头恢复实时预览。
4. 切换模型时摄像头不会重启，MediaPipe 模型按需懒加载（首次创建可能慢 0.5–2s）。
5. 不用时点击 **关闭摄像头** 释放资源；关闭主窗口时所有模型自动释放。

---

## 关键设计

- **单路视频流**：所有模型共享同一个 `cv2.VideoCapture`，切换模型只更换处理函数，不重启摄像头，切换即时无感。
- **懒加载**：每个 `mediapipe.solutions.X` 实例只在第一次被选中时创建，避免冷启动慢。
- **状态栏**：仅显示摄像头分辨率与实时 FPS。
- **QImage 显示**：`cv2 → RGB → QImage → QLabel.setPixmap(scaled)`，按标签尺寸保持比例。

---

## 常见问题

- **摄像头打不开**：检查是否被其他程序占用，或把 `main.py` 中 `cv2.VideoCapture(0)` 的索引改为 `1`、`2` 试其他设备。
- **第一次点击模型很慢**：MediaPipe 首次创建解决方案实例时需要下载/编译计算图，约 0.5–2s，后续切换秒切。
- **想禁用某个模型**：注释掉 `main.py` 中对应的 `self._ensure_model(key)` 调用即可。

---

