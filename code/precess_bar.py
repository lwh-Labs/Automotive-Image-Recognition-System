# -*- coding: utf-8 -*-
# 进度条，显示视频保存进度信息。允许用户通过点击“取消保存”按钮来取消操作。
from PyQt5.QtWidgets import QDialog, QLabel, QProgressBar, QPushButton, QVBoxLayout, QHBoxLayout
class ProgressBar(QDialog):
    def __init__(self, parent=None):#初始化对话框。
        super(ProgressBar, self).__init__(parent)
        self.resize(350, 100)#设置对话框的大小为宽350像素，高100像素。
        self.setWindowTitle(self.tr("视频保存进度信息"))#设置对话框的标题
        self.TipLabel = QLabel(self.tr("当前帧/总帧数:0/0"))
        self.FeatLabel = QLabel(self.tr("保存进度:"))
        self.FeatProgressBar = QProgressBar(self)#创建一个QProgressBar对象用于显示进度条。
        self.FeatProgressBar.setMinimum(0)
        self.FeatProgressBar.setMaximum(100)  # 总进程换算为100
        self.FeatProgressBar.setValue(0)  # 进度条初始值为0
        TipLayout = QHBoxLayout()#创建两个水平布局（QHBoxLayout），用于组织标签和进度条。
        TipLayout.addWidget(self.TipLabel)
        FeatLayout = QHBoxLayout()
        FeatLayout.addWidget(self.FeatLabel)
        FeatLayout.addWidget(self.FeatProgressBar)
        self.cancelButton = QPushButton('取消保存', self)#创建一个按钮，用于取消保存操作。
        buttonlayout = QHBoxLayout()#创建另一个水平布局，用于组织取消按钮。
        buttonlayout.addStretch(1)
        buttonlayout.addWidget(self.cancelButton)
        layout = QVBoxLayout()#创建一个垂直布局（QVBoxLayout），用于组织所有的布局。
        layout.addLayout(FeatLayout)#将垂直布局设置为对话框的布局。
        layout.addLayout(TipLayout)
        layout.addLayout(buttonlayout)
        self.setLayout(layout)
        self.cancelButton.clicked.connect(self.onCancel)#将取消按钮的点击信号连接到onCancel槽函数，当按钮被点击时，会调用onCancel方法。
        # self.show()
    def setValue(self, start, end, progress):#更新进度条和当前帧数的显示。
        self.TipLabel.setText(self.tr("当前帧/总帧数:" + "   " + str(start) + "/" + str(end)))
        self.FeatProgressBar.setValue(progress)#progress参数用于更新进度条的值
    def onCancel(self, event):#定义一个方法作为取消按钮的槽函数，当点击取消按钮时，会关闭对话框。
        self.close()