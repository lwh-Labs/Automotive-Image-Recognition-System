from PyQt5 import QtCore, QtGui, QtWidgets
class Ui_MainWindow(object):
    def setupUi(self, MainWindow):#用于初始化和设置主窗口界面
        # 设置窗口基本属性
        MainWindow.setObjectName("MainWindow")
        MainWindow.setFixedSize(1250, 830)
        MainWindow.setWindowIcon(QtGui.QIcon("D:\Vehicle\icons\car.png"))
        # 创建中心部件
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        MainWindow.setCentralWidget(self.centralwidget)
        # 设置整个窗口的背景图片并设置透明度
        self.set_background(MainWindow)
        # 创建主要布局框架
        self.create_frames()
        # 创建UI组件
        self.create_components()
        # 设置状态栏
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)
        # 设置文本
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
    def set_background(self, MainWindow):#设置窗口的背景图片，并调整透明度
        # 创建背景图片标签
        self.bg_label = QtWidgets.QLabel(self.centralwidget)
        self.bg_label.setGeometry(QtCore.QRect(0, 0, 1250, 830))  # 窗口大小
        self.bg_label.setStyleSheet("background-image: url(D:/Vehicle/icons/1.jpg);")
        # 设置透明度
        opacity_effect = QtWidgets.QGraphicsOpacityEffect()
        opacity_effect.setOpacity(0.3)  # 设置透明度，值范围是0到1
        self.bg_label.setGraphicsEffect(opacity_effect)
    def create_frames(self):#创建了窗口中的框架布局
        frames = [
            ("frame", self.centralwidget, 10, 100, 791, 711),
            ("frame_2", None, 10, 0, 771, 481),
            ("frame_3", None, 10, 480, 771, 221),
            ("frame_4", self.centralwidget, 810, 100, 431, 711),
            ("frame_5", self.centralwidget, 10, 10, 1231, 91)
        ]
        for name, parent, x, y, w, h in frames:
            frame = QtWidgets.QFrame(parent or self.frame)
            frame.setGeometry(QtCore.QRect(x, y, w, h))
            frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
            frame.setFrameShadow(QtWidgets.QFrame.Raised)
            setattr(self, name, frame)
    def create_components(self):
        #创建了窗口中的UI组件，如图像显示标签、表格、文件输入组件、结果展示组件、操作按钮和标题。
        self.label_show = QtWidgets.QLabel(self.frame_2)
        self.label_show.setGeometry(QtCore.QRect(0, 0, 771, 480))
        self.label_show.setText("")
        # 创建其他组件
        self.create_table()
        self.create_file_inputs()
        self.create_result_display()
        self.create_operation_buttons()
        self.create_title()
    def create_table(self):
        #创建了一个表格组件，用于显示检测结果和位置信息。它设置了表头和列宽。
        self.groupBox_3 = QtWidgets.QGroupBox(self.frame_3)
        self.groupBox_3.setGeometry(QtCore.QRect(0, 10, 771, 221))
        self.groupBox_3.setFont(QtGui.QFont("华文楷体", 16))
        # 创建表格
        self.tableWidget = QtWidgets.QTableWidget(self.groupBox_3)
        self.tableWidget.setGeometry(QtCore.QRect(10, 30, 751, 181))
        self.tableWidget.setFont(QtGui.QFont("华文楷体", 14))
        self.tableWidget.setColumnCount(5)
        # 设置表头
        headers = ["序号", "文件路径", "类别", "置信度", "坐标位置"]
        for i, header in enumerate(headers):
            item = QtWidgets.QTableWidgetItem(header)
            self.tableWidget.setHorizontalHeaderItem(i, item)
        # 设置列宽，使其填满整个表格宽度
        self.tableWidget.setColumnWidth(0, 60)  # 序号列
        self.tableWidget.setColumnWidth(1, 280)  # 文件路径列
        self.tableWidget.setColumnWidth(2, 140)  # 类别列
        self.tableWidget.setColumnWidth(3, 100)  # 置信度列
        self.tableWidget.setColumnWidth(4, 171)  # 坐标位置列
    def create_file_inputs(self):
        #创建了文件输入组件，包括图片文件、视频文件和摄像头输入的选择和按钮。
        self.groupBox = QtWidgets.QGroupBox(self.frame_4)
        self.groupBox.setGeometry(QtCore.QRect(0, 0, 431, 171))
        self.groupBox.setFont(QtGui.QFont("华文楷体", 16))
        # 创建输入框和按钮
        inputs = [
            ("PiclineEdit", "请选择图片文件", "PicBtn", "D:/Vehicle/icons/photo.png", 40),
            ("VideolineEdit", "请选择视频文件", "VideoBtn", "D:/Vehicle/icons/video.png", 80),
            ("CaplineEdit", "摄像头未开启", "CapBtn", "D:/Vehicle/icons/camera.png", 120)]
        for name, placeholder, btn_name, icon, y in inputs:
            # 创建输入框
            line_edit = QtWidgets.QLineEdit(self.groupBox)
            line_edit.setGeometry(QtCore.QRect(70, y, 311, 31))
            line_edit.setPlaceholderText(placeholder)
            setattr(self, name, line_edit)
            # 创建按钮
            btn = QtWidgets.QPushButton(self.groupBox)
            btn.setGeometry(QtCore.QRect(30, y, 30, 30))
            btn.setStyleSheet(f"border-image: url({icon});")
            setattr(self, btn_name, btn)
        # 添加文件夹按钮
        self.FilesBtn = QtWidgets.QPushButton(self.groupBox)
        self.FilesBtn.setGeometry(QtCore.QRect(390, 40, 30, 30))
        self.FilesBtn.setStyleSheet("border-image: url(D:/Vehicle/icons/floder.png);")
    def create_result_display(self):
        #创建了检测结果的显示组件，包括标签和下拉框，用于展示检测结果的详细信息。
        self.groupBox_2 = QtWidgets.QGroupBox(self.frame_4)
        self.groupBox_2.setGeometry(QtCore.QRect(0, 180, 431, 371))
        self.groupBox_2.setFont(QtGui.QFont("华文楷体", 16))
        labels = [
            ("用时", "time_lb", 10, 40),# 创建标签和显示组件
            ("总数目", "label_nums", 185, 40),
            ("目标选择", "comboBox", 10, 90),
            ("类型", "type_lb", 10, 140),
            ("置信度", "label_conf", 185, 140),
            ("目标位置", None, 10, 190)]
        for text, name, x, y in labels:
            if text == "目标选择":
                self.comboBox = QtWidgets.QComboBox(self.groupBox_2)
                self.comboBox.setGeometry(QtCore.QRect(x + 150, y, 240, 30))
                label = QtWidgets.QLabel(self.groupBox_2)
                label.setGeometry(QtCore.QRect(x, y, 120, 30))
                label.setFont(QtGui.QFont("华文楷体", 16))
                label.setText(text + "：")
            else:
                label = QtWidgets.QLabel(self.groupBox_2)
                label.setGeometry(QtCore.QRect(x, y, 120, 30))
                label.setFont(QtGui.QFont("华文楷体", 16))
                label.setText(text + "：")
                if name:
                    value_label = QtWidgets.QLabel(self.groupBox_2)
                    value_label.setGeometry(QtCore.QRect(x + 90, y, 80, 30))
                    value_label.setFont(QtGui.QFont("Arial", 14, QtGui.QFont.Bold))
                    palette = QtGui.QPalette()
                    palette.setColor(QtGui.QPalette.WindowText, QtGui.QColor(255, 0, 0))
                    value_label.setPalette(palette)
                    setattr(self, name, value_label)
        pos_labels = [
            ("xmin", 20, 240, 80), # 添加位置信息标签
            ("ymin", 210, 240, 80),
            ("xmax", 20, 280, 80),
            ("ymax", 210, 280, 80)
        ]
        for name, x, y, width in pos_labels:
            # 创建标签
            label = QtWidgets.QLabel(self.groupBox_2)
            label.setGeometry(QtCore.QRect(x, y, width, 30))
            label.setFont(QtGui.QFont("华文楷体", 16, QtGui.QFont.Bold))
            label.setText(f"{name}：")
            # 创建值标签
            value_label = QtWidgets.QLabel(self.groupBox_2)
            value_label.setGeometry(QtCore.QRect(x + width, y, 50, 30))
            value_label.setFont(QtGui.QFont("Arial", 16, QtGui.QFont.Bold))
            value_label.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
            palette = QtGui.QPalette()
            palette.setColor(QtGui.QPalette.WindowText, QtGui.QColor(255, 0, 0))
            value_label.setPalette(palette)
            setattr(self, f"label_{name}", value_label)
    def create_operation_buttons(self):
        #创建了操作按钮，如保存和退出按钮。
        self.groupBox_4 = QtWidgets.QGroupBox(self.frame_4)
        self.groupBox_4.setGeometry(QtCore.QRect(0, 560, 431, 141))
        self.groupBox_4.setFont(QtGui.QFont("华文楷体", 16))
        # 创建保存和退出按钮
        buttons = [
            ("SaveBtn", "保存", "D:/Vehicle/icons/保存.png", 30),
            ("ExitBtn", "退出", "D:/Vehicle/icons/退出.png", 250)
        ]
        for name, text, icon, x in buttons:
            btn = QtWidgets.QPushButton(self.groupBox_4)
            btn.setGeometry(QtCore.QRect(x, 50, 151, 51))
            btn.setIcon(QtGui.QIcon(icon))
            btn.setIconSize(QtCore.QSize(30, 30))
            btn.setText(text)
            setattr(self, name, btn)
    def create_title(self):
        # 创建主标题
        self.label_3 = QtWidgets.QLabel(self.frame_5)
        self.label_3.setGeometry(QtCore.QRect(280, 0, 811, 51))
        self.label_3.setFont(QtGui.QFont("华文楷体", 30))
        # 创建副标题
        self.label_2 = QtWidgets.QLabel(self.frame_5)
        self.label_2.setGeometry(QtCore.QRect(20, 60, 311, 21))
        font = QtGui.QFont("华文楷体", 14)
        font.setUnderline(True)
        self.label_2.setFont(font)
    def retranslateUi(self, MainWindow):#设置了界面上的所有文本
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "基于深度学习的汽车图像识别系统"))    # 设置窗口标题
        self.groupBox.setTitle(_translate("MainWindow", "文件导入"))# 设置组标题
        self.groupBox_2.setTitle(_translate("MainWindow", "检测结果"))
        self.groupBox_3.setTitle(_translate("MainWindow", "检测结果与位置信息"))
        self.groupBox_4.setTitle(_translate("MainWindow", "操作"))
        self.label_3.setText(_translate("MainWindow", "基于深度学习的汽车图像识别系统")) # 设置标题文本
        self.label_2.setText(_translate("MainWindow", "汽车图像识别"))
