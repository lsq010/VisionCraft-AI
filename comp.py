# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'comp.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_VisionAIStudio(object):
    def setupUi(self, VisionAIStudio):
        if not VisionAIStudio.objectName():
            VisionAIStudio.setObjectName(u"VisionAIStudio")
        VisionAIStudio.resize(1100, 630)
        VisionAIStudio.setStyleSheet(u"QWidget#VisionAIStudio{background:#f5f6f8;font-family:'Microsoft YaHei','PingFang SC','Segoe UI',sans-serif;color:#222;}\n"
"QLabel#lblTitle{color:#111;font-size:18px;font-weight:600;background:transparent;}\n"
"QLabel#lblStatusDot{color:#22c55e;font-size:20px;background:transparent;font-weight:700;}\n"
"QFrame#videoFrame{background:#0b0b0b;border:1px solid #e5e7eb;border-radius:8px;}\n"
"QLabel#lblVideo{background:transparent;color:#9ca3af;}\n"
"QLabel#lblStatus{color:#374151;font-size:12px;background:transparent;}\n"
"QLabel#sectionTitle{color:#111;font-size:13px;font-weight:700;background:transparent;padding-top:6px;}\n"
"QLabel#groupTitle{color:#111;font-size:13px;font-weight:600;background:transparent;}\n"
"QFrame#rightPanel{background:#ffffff;border:1px solid #e5e7eb;border-radius:10px;}\n"
"QFrame#rightPanel QFrame{background:transparent;border:none;}\n"
"QPushButton{background:#ffffff;border:1px solid #d1d5db;border-radius:8px;padding:6px 10px;color:#1f2937;font-size:12px;text-align:left;}\n"
"QPushBut"
                        "ton:hover{background:#f3f4f6;border-color:#9ca3af;}\n"
"QPushButton:pressed{background:#e5e7eb;}\n"
"QPushButton#btnOpenCam{background:#10b981;border:1px solid #10b981;color:#ffffff;font-weight:600;}\n"
"QPushButton#btnOpenCam:hover{background:#059669;border-color:#059669;}\n"
"QPushButton#btnCloseCam{background:#f3f4f6;color:#9ca3af;}\n"
"QPushButton#btnCloseCam:hover{background:#e5e7eb;}\n"
"QPushButton#btnCapture{background:#6366f1;border:1px solid #6366f1;color:#ffffff;font-weight:600;}\n"
"QPushButton#btnCapture:hover{background:#4f46e5;border-color:#4f46e5;}\n"
"QPushButton#btnCapture:disabled{background:#f3f4f6;color:#9ca3af;border:1px solid #e5e7eb;}\n"
"QPushButton#btnSave{background:#10b981;border:1px solid #10b981;color:#ffffff;font-weight:600;}\n"
"QPushButton#btnSave:hover{background:#059669;border-color:#059669;}\n"
"QPushButton#btnSave:disabled{background:#f3f4f6;color:#9ca3af;border:1px solid #e5e7eb;}\n"
"QPushButton:checked{background:#e0f2fe;border:1px solid #38bdf8;color:#0369a1;font-weight"
                        ":600;}\n"
"QPushButton:checked:hover{background:#bae6fd;}\n"
"QLabel#modelIcon{color:#2563eb;font-size:13px;font-weight:700;background:transparent;border:1px solid #dbeafe;border-radius:4px;padding:0 4px;}\n"
"QLabel#lblVersion{color:#6b7280;font-size:12px;background:transparent;}")
        self.mainLayout = QHBoxLayout(VisionAIStudio)
        self.mainLayout.setSpacing(12)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(14, 14, 14, 14)
        self.leftArea = QWidget(VisionAIStudio)
        self.leftArea.setObjectName(u"leftArea")
        self.leftLayout = QVBoxLayout(self.leftArea)
        self.leftLayout.setSpacing(8)
        self.leftLayout.setObjectName(u"leftLayout")
        self.leftLayout.setContentsMargins(0, 0, 0, 0)
        self.titleBar = QWidget(self.leftArea)
        self.titleBar.setObjectName(u"titleBar")
        self.titleBarLayout = QHBoxLayout(self.titleBar)
        self.titleBarLayout.setSpacing(6)
        self.titleBarLayout.setObjectName(u"titleBarLayout")
        self.titleBarLayout.setContentsMargins(0, 0, 0, 0)
        self.lblTitle = QLabel(self.titleBar)
        self.lblTitle.setObjectName(u"lblTitle")

        self.titleBarLayout.addWidget(self.lblTitle)

        self.lblStatusDot = QLabel(self.titleBar)
        self.lblStatusDot.setObjectName(u"lblStatusDot")

        self.titleBarLayout.addWidget(self.lblStatusDot)

        self.titleSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.titleBarLayout.addItem(self.titleSpacer)


        self.leftLayout.addWidget(self.titleBar)

        self.videoFrame = QFrame(self.leftArea)
        self.videoFrame.setObjectName(u"videoFrame")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.videoFrame.sizePolicy().hasHeightForWidth())
        self.videoFrame.setSizePolicy(sizePolicy)
        self.videoLayout = QVBoxLayout(self.videoFrame)
        self.videoLayout.setObjectName(u"videoLayout")
        self.videoLayout.setContentsMargins(0, 0, 0, 0)
        self.lblVideo = QLabel(self.videoFrame)
        self.lblVideo.setObjectName(u"lblVideo")
        self.lblVideo.setAlignment(Qt.AlignCenter)
        self.lblVideo.setMinimumSize(QSize(600, 400))
        self.lblVideo.setScaledContents(False)

        self.videoLayout.addWidget(self.lblVideo)


        self.leftLayout.addWidget(self.videoFrame)

        self.lblStatus = QLabel(self.leftArea)
        self.lblStatus.setObjectName(u"lblStatus")
        self.lblStatus.setAlignment(Qt.AlignCenter)
        self.lblStatus.setMaximumSize(QSize(16777215, 22))

        self.leftLayout.addWidget(self.lblStatus)


        self.mainLayout.addWidget(self.leftArea)

        self.rightPanel = QFrame(VisionAIStudio)
        self.rightPanel.setObjectName(u"rightPanel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.rightPanel.sizePolicy().hasHeightForWidth())
        self.rightPanel.setSizePolicy(sizePolicy1)
        self.rightPanel.setMinimumSize(QSize(300, 0))
        self.rightPanel.setMaximumSize(QSize(320, 16777215))
        self.rightLayout = QVBoxLayout(self.rightPanel)
        self.rightLayout.setSpacing(10)
        self.rightLayout.setObjectName(u"rightLayout")
        self.rightLayout.setContentsMargins(14, 14, 14, 14)
        self.sectionTitle = QLabel(self.rightPanel)
        self.sectionTitle.setObjectName(u"sectionTitle")

        self.rightLayout.addWidget(self.sectionTitle)

        self.groupTitle = QLabel(self.rightPanel)
        self.groupTitle.setObjectName(u"groupTitle")

        self.rightLayout.addWidget(self.groupTitle)

        self.wcBox = QWidget(self.rightPanel)
        self.wcBox.setObjectName(u"wcBox")
        self.wcLayout = QHBoxLayout(self.wcBox)
        self.wcLayout.setSpacing(8)
        self.wcLayout.setObjectName(u"wcLayout")
        self.wcLayout.setContentsMargins(0, 0, 0, 0)
        self.btnOpenCam = QPushButton(self.wcBox)
        self.btnOpenCam.setObjectName(u"btnOpenCam")
        self.btnOpenCam.setMinimumSize(QSize(0, 34))

        self.wcLayout.addWidget(self.btnOpenCam)

        self.btnCloseCam = QPushButton(self.wcBox)
        self.btnCloseCam.setObjectName(u"btnCloseCam")
        self.btnCloseCam.setMinimumSize(QSize(0, 34))

        self.wcLayout.addWidget(self.btnCloseCam)


        self.rightLayout.addWidget(self.wcBox)

        self.snapBox = QWidget(self.rightPanel)
        self.snapBox.setObjectName(u"snapBox")
        self.snapLayout = QHBoxLayout(self.snapBox)
        self.snapLayout.setSpacing(8)
        self.snapLayout.setObjectName(u"snapLayout")
        self.snapLayout.setContentsMargins(0, 0, 0, 0)
        self.btnCapture = QPushButton(self.snapBox)
        self.btnCapture.setObjectName(u"btnCapture")
        self.btnCapture.setMinimumSize(QSize(0, 34))

        self.snapLayout.addWidget(self.btnCapture)

        self.btnSave = QPushButton(self.snapBox)
        self.btnSave.setObjectName(u"btnSave")
        self.btnSave.setEnabled(False)
        self.btnSave.setMinimumSize(QSize(0, 34))

        self.snapLayout.addWidget(self.btnSave)


        self.rightLayout.addWidget(self.snapBox)

        self.groupTitle1 = QLabel(self.rightPanel)
        self.groupTitle1.setObjectName(u"groupTitle1")

        self.rightLayout.addWidget(self.groupTitle1)

        self.modelsBox = QWidget(self.rightPanel)
        self.modelsBox.setObjectName(u"modelsBox")
        self.modelsGrid = QGridLayout(self.modelsBox)
        self.modelsGrid.setObjectName(u"modelsGrid")
        self.modelsGrid.setHorizontalSpacing(8)
        self.modelsGrid.setVerticalSpacing(8)
        self.modelsGrid.setContentsMargins(0, 0, 0, 0)
        self.btnFaceDet = QPushButton(self.modelsBox)
        self.btnFaceDet.setObjectName(u"btnFaceDet")
        self.btnFaceDet.setCheckable(True)
        self.btnFaceDet.setAutoExclusive(True)
        self.btnFaceDet.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnFaceDet, 0, 0, 1, 1)

        self.btnFaceMesh = QPushButton(self.modelsBox)
        self.btnFaceMesh.setObjectName(u"btnFaceMesh")
        self.btnFaceMesh.setCheckable(True)
        self.btnFaceMesh.setAutoExclusive(True)
        self.btnFaceMesh.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnFaceMesh, 0, 1, 1, 1)

        self.btnHolistic = QPushButton(self.modelsBox)
        self.btnHolistic.setObjectName(u"btnHolistic")
        self.btnHolistic.setCheckable(True)
        self.btnHolistic.setAutoExclusive(True)
        self.btnHolistic.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnHolistic, 1, 0, 1, 1)

        self.btnPose = QPushButton(self.modelsBox)
        self.btnPose.setObjectName(u"btnPose")
        self.btnPose.setCheckable(True)
        self.btnPose.setAutoExclusive(True)
        self.btnPose.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnPose, 1, 1, 1, 1)

        self.btnHand = QPushButton(self.modelsBox)
        self.btnHand.setObjectName(u"btnHand")
        self.btnHand.setCheckable(True)
        self.btnHand.setAutoExclusive(True)
        self.btnHand.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnHand, 2, 0, 1, 1)

        self.btnSeg = QPushButton(self.modelsBox)
        self.btnSeg.setObjectName(u"btnSeg")
        self.btnSeg.setCheckable(True)
        self.btnSeg.setAutoExclusive(True)
        self.btnSeg.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnSeg, 2, 1, 1, 1)

        self.btnIris = QPushButton(self.modelsBox)
        self.btnIris.setObjectName(u"btnIris")
        self.btnIris.setCheckable(True)
        self.btnIris.setAutoExclusive(True)
        self.btnIris.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnIris, 3, 0, 1, 1)

        self.btnObjectron = QPushButton(self.modelsBox)
        self.btnObjectron.setObjectName(u"btnObjectron")
        self.btnObjectron.setCheckable(True)
        self.btnObjectron.setAutoExclusive(True)
        self.btnObjectron.setMinimumSize(QSize(0, 34))

        self.modelsGrid.addWidget(self.btnObjectron, 3, 1, 1, 1)


        self.rightLayout.addWidget(self.modelsBox)

        self.groupTitle2 = QLabel(self.rightPanel)
        self.groupTitle2.setObjectName(u"groupTitle2")

        self.rightLayout.addWidget(self.groupTitle2)

        self.versionBox = QWidget(self.rightPanel)
        self.versionBox.setObjectName(u"versionBox")
        self.versionLayout = QHBoxLayout(self.versionBox)
        self.versionLayout.setObjectName(u"versionLayout")
        self.versionLayout.setContentsMargins(0, 0, 0, 0)
        self.lblVersion = QLabel(self.versionBox)
        self.lblVersion.setObjectName(u"lblVersion")

        self.versionLayout.addWidget(self.lblVersion)

        self.versionSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.versionLayout.addItem(self.versionSpacer)

        self.lblVersionVal = QLabel(self.versionBox)
        self.lblVersionVal.setObjectName(u"lblVersionVal")

        self.versionLayout.addWidget(self.lblVersionVal)


        self.rightLayout.addWidget(self.versionBox)

        self.rightBottomSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.rightLayout.addItem(self.rightBottomSpacer)


        self.mainLayout.addWidget(self.rightPanel)


        self.retranslateUi(VisionAIStudio)

        QMetaObject.connectSlotsByName(VisionAIStudio)
    # setupUi

    def retranslateUi(self, VisionAIStudio):
        VisionAIStudio.setWindowTitle(QCoreApplication.translate("VisionAIStudio", u"\u89c6\u89c9AI\u5de5\u4f5c\u5ba4", None))
        self.lblTitle.setText(QCoreApplication.translate("VisionAIStudio", u"\u89c6\u89c9AI\u5de5\u4f5c\u5ba4", None))
        self.lblStatusDot.setText(QCoreApplication.translate("VisionAIStudio", u"\u25cf", None))
        self.lblVideo.setText(QCoreApplication.translate("VisionAIStudio", u"\u6444\u50cf\u5934\u672a\u5f00\u542f", None))
        self.lblStatus.setText(QCoreApplication.translate("VisionAIStudio", u"\u6444\u50cf\u5934\uff1a\u5df2\u7981\u7528  |  \u5e27\u7387\uff1a0.0", None))
        self.sectionTitle.setText(QCoreApplication.translate("VisionAIStudio", u"\u63a7\u5236\u9762\u677f", None))
        self.groupTitle.setText(QCoreApplication.translate("VisionAIStudio", u"\u6444\u50cf\u5934\u63a7\u5236", None))
        self.btnOpenCam.setText(QCoreApplication.translate("VisionAIStudio", u"\u6253\u5f00\u6444\u50cf\u5934", None))
        self.btnCloseCam.setText(QCoreApplication.translate("VisionAIStudio", u"\u5173\u95ed\u6444\u50cf\u5934", None))
        self.btnCapture.setText(QCoreApplication.translate("VisionAIStudio", u"\u622a\u56fe", None))
        self.btnSave.setText(QCoreApplication.translate("VisionAIStudio", u"\u4fdd\u5b58", None))
        self.groupTitle1.setText(QCoreApplication.translate("VisionAIStudio", u"AI\u6a21\u578b\uff08\u4e94\u7247\u6a21\u5f0f\uff09", None))
        self.btnFaceDet.setText(QCoreApplication.translate("VisionAIStudio", u"\U0001f464  \U00004eba\U00008138\U000068c0\U00006d4b", None))
        self.btnFaceMesh.setText(QCoreApplication.translate("VisionAIStudio", u"\u25c9  \u9762\u90e8\u7f51\u7edc", None))
        self.btnHolistic.setText(QCoreApplication.translate("VisionAIStudio", u"\u2318  \u6574\u4f53", None))
        self.btnPose.setText(QCoreApplication.translate("VisionAIStudio", u"\u25a4  \u5a92\u4f53\u7ba1\u9053", None))
        self.btnHand.setText(QCoreApplication.translate("VisionAIStudio", u"\u270b  \u624b", None))
        self.btnSeg.setText(QCoreApplication.translate("VisionAIStudio", u"\u25d0  \u5206\u5272", None))
        self.btnIris.setText(QCoreApplication.translate("VisionAIStudio", u"\u25c9  \u77b3\u5b54", None))
        self.btnObjectron.setText(QCoreApplication.translate("VisionAIStudio", u"\u25a3  3D\u7269\u4f53\u68c0\u6d4b", None))
        self.groupTitle2.setText(QCoreApplication.translate("VisionAIStudio", u"\u6846\u67b6\u8bbe\u7f6e", None))
        self.lblVersion.setText(QCoreApplication.translate("VisionAIStudio", u"MediaPipe\u7248\u672c", None))
        self.lblVersionVal.setText(QCoreApplication.translate("VisionAIStudio", u"v0.10.21", None))
    # retranslateUi

