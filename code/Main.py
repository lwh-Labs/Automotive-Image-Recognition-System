# -*- coding: utf-8 -*-
from PyQt5.QtWidgets import (QApplication, QMainWindow, QFileDialog,
                             QMessageBox, QHeaderView, QTableWidgetItem)
from PyQt5.QtCore import QTimer, Qt, QCoreApplication
import sys
import os
import time
import cv2
import numpy as np
import torch
from ultralytics import YOLO
import detect_tools as tools
import Config
import datetime
from UiMain import Ui_MainWindow
from precess_bar import ProgressBar
from PyQt5.QtCore import QThread, pyqtSignal
class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.init_ui()
        self.init_model()
        self.connect_signals()
    def init_ui(self):
        """初始化UI"""
        # 初始化表格
        self.ui.tableWidget.verticalHeader().setSectionResizeMode(QHeaderView.Fixed)
        self.ui.tableWidget.verticalHeader().setDefaultSectionSize(40)
        self.ui.tableWidget.verticalHeader().setVisible(False)
        # 初始化变量
        self.cap = None
        self.is_camera_open = False
        self.current_file = None
        self.timer_video = QTimer()
        self.timer_video.timeout.connect(self.show_video_frame)
    def init_model(self):
        """初始化模型"""
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.model = YOLO(Config.model_path, task='detect')
        self.model(np.zeros((48, 48, 3)), device=self.device)
        self.conf = 0.25
        self.iou = 0.7
    def connect_signals(self):
        """连接信号槽"""
        self.ui.PicBtn.clicked.connect(self.open_img)
        self.ui.VideoBtn.clicked.connect(self.open_video)
        self.ui.CapBtn.clicked.connect(self.toggle_camera)
        self.ui.SaveBtn.clicked.connect(self.save_results)
        self.ui.ExitBtn.clicked.connect(self.close_application)
        self.ui.FilesBtn.clicked.connect(self.process_batch)
        self.ui.comboBox.activated.connect(self.on_combobox_changed)
    def detect_image(self, img):
        """检测图像"""
        t1 = time.time()
        results = self.model(img, conf=self.conf, iou=self.iou)[0]
        t2 = time.time()
        return {
            'location_list': [list(map(int, e)) for e in results.boxes.xyxy.tolist()],
            'cls_list': [int(i) for i in results.boxes.cls.tolist()],
            'conf_list': ['%.2f %%' % (c * 100) for c in results.boxes.conf.tolist()],
            'plot_img': results.plot(),
            'time': '{:.3f} s'.format(t2 - t1)
        }
    def update_ui(self, results, file_path=None):
        """更新UI显示"""
        target_nums = len(results['cls_list'])
        self.ui.label_nums.setText(str(target_nums))
        if target_nums >= 1:
            self.ui.type_lb.setText(Config.CH_names[results['cls_list'][0]])
            self.ui.label_conf.setText(str(results['conf_list'][0]))
            self.ui.label_xmin.setText(str(results['location_list'][0][0]))
            self.ui.label_ymin.setText(str(results['location_list'][0][1]))
            self.ui.label_xmax.setText(str(results['location_list'][0][2]))
            self.ui.label_ymax.setText(str(results['location_list'][0][3]))
        self.ui.time_lb.setText(results['time'])
        # 更新下拉框
        choose_list = ['全部'] + [f"{Config.names[id]}_{i}"
                                  for i, id in enumerate(results['cls_list'])]
        self.ui.comboBox.clear()
        self.ui.comboBox.addItems(choose_list)
        # 更新图像显示
        h, w = results['plot_img'].shape[:2]
        ratio = w / h
        if ratio >= 770 / 480:
            new_w, new_h = 770, int(770 / ratio)
        else:
            new_h, new_w = 480, int(480 * ratio)
        resized = cv2.resize(results['plot_img'], (new_w, new_h))
        self.ui.label_show.setPixmap(tools.cvimg_to_qpiximg(resized))
        self.ui.label_show.setAlignment(Qt.AlignCenter)
        if file_path:
            self.update_table(results, file_path)
        self.last_results = results
    def update_table(self, results, file_path):
        """更新表格"""
        self.ui.tableWidget.setRowCount(0)
        for i, (loc, cls, conf) in enumerate(zip(
                results['location_list'], results['cls_list'], results['conf_list'])):
            row = self.ui.tableWidget.rowCount()
            self.ui.tableWidget.insertRow(row)
            items = [
                (str(row + 1), Qt.AlignCenter),
                (str(file_path), Qt.AlignLeft),
                (Config.CH_names[cls], Qt.AlignCenter),
                (str(conf), Qt.AlignCenter),
                (str(loc), Qt.AlignLeft)
            ]
            for col, (text, align) in enumerate(items):
                item = QTableWidgetItem(text)
                item.setTextAlignment(align | Qt.AlignVCenter)
                self.ui.tableWidget.setItem(row, col, item)
        self.ui.tableWidget.scrollToBottom()
    def open_img(self):
        """打开图片"""
        if self.cap:
            self.cap.release()
            self.cap = None
            self.is_camera_open = False
            self.ui.CaplineEdit.setText('摄像头未开启')
        file_path, _ = QFileDialog.getOpenFileName(
            self, '打开图片', './',
            "Image files (*.jpg *.jpeg *.png *.bmp)")
        if not file_path:
            return
        self.current_file = file_path
        self.ui.PiclineEdit.setText(file_path)
        img = tools.img_cvread(file_path)
        results = self.detect_image(img)
        self.update_ui(results, file_path)
    def open_video(self):
        """打开视频"""
        if self.is_camera_open:
            self.toggle_camera()
        file_path, _ = QFileDialog.getOpenFileName(
            self, '打开视频', './',
            "Video files (*.avi *.mp4 *.wmv *.mkv)")
        if not file_path:
            return
        self.current_file = file_path
        self.ui.VideolineEdit.setText(file_path)
        self.cap = cv2.VideoCapture(file_path)
        self.timer_video.start(30)
    def show_video_frame(self):
        """显示视频帧"""
        if self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                self.current_frame = frame  # 存储当前帧
                results = self.detect_image(frame)
                self.update_ui(results)
            else:
                self.timer_video.stop()
                self.cap.release()
                self.cap = None
    def toggle_camera(self):
        """切换摄像头状态"""
        self.is_camera_open = not self.is_camera_open
        if self.is_camera_open:
            self.cap = cv2.VideoCapture(0)
            if self.cap.isOpened():
                self.ui.CaplineEdit.setText('摄像头开启')
                self.timer_video.start(30)
            else:
                self.is_camera_open = False
                self.ui.CaplineEdit.setText('摄像头未开启')
                QMessageBox.warning(self, '提示', '无法打开摄像头！')
        else:
            self.ui.CaplineEdit.setText('摄像头未开启')
            if self.cap:
                self.timer_video.stop()
                self.cap.release()
                self.cap = None
    def on_combobox_changed(self):
        """下拉框选择改变"""
        if not hasattr(self, 'last_results'):
            return
        com_text = self.ui.comboBox.currentText()
        if com_text == '全部':
            # 显示所有目标
            cur_box = self.last_results['location_list']
            cur_img = self.last_results['plot_img']  # 使用原始的检测结果图像
            self.ui.type_lb.setText(Config.CH_names[self.last_results['cls_list'][0]])
            self.ui.label_conf.setText(str(self.last_results['conf_list'][0]))
        else:
            # 获取选中目标的索引
            index = int(com_text.split('_')[-1])
            cur_box = [self.last_results['location_list'][index]]
            # 重新检测并只显示选中的目标
            results = self.model(self.current_file, conf=self.conf, iou=self.iou)[0]
            # 只保留选中的目标
            results.boxes = results.boxes[index:index + 1]
            cur_img = results.plot()  # 使用YOLO的绘图方法
            self.ui.type_lb.setText(Config.CH_names[self.last_results['cls_list'][index]])
            self.ui.label_conf.setText(str(self.last_results['conf_list'][index]))
        # 更新位置信息
        self.ui.label_xmin.setText(str(cur_box[0][0]))
        self.ui.label_ymin.setText(str(cur_box[0][1]))
        self.ui.label_xmax.setText(str(cur_box[0][2]))
        self.ui.label_ymax.setText(str(cur_box[0][3]))
        # 更新图像显示
        h, w = cur_img.shape[:2]
        ratio = w / h
        if ratio >= 770 / 480:
            new_w, new_h = 770, int(770 / ratio)
        else:
            new_h, new_w = 480, int(480 * ratio)
        resize_cvimg = cv2.resize(cur_img, (new_w, new_h))
        self.ui.label_show.setPixmap(tools.cvimg_to_qpiximg(resize_cvimg))
        self.ui.label_show.setAlignment(Qt.AlignCenter)
    def save_results(self):
        """保存检测结果"""
        if not hasattr(self, 'last_results'):
            QMessageBox.warning(self, '提示', '当前没有可保存的检测结果！')
            return
        if not os.path.exists(Config.save_path):
            os.makedirs(Config.save_path)
        # 获取当前时间戳
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        com_text = self.ui.comboBox.currentText()
        # 如果选择的是视频
        if self.cap and not self.is_camera_open:
            # 保存视频
            reply = QMessageBox.question(self, '提示',
                                         '保存视频检测结果可能需要较长时间，是否继续？',
                                         QMessageBox.Yes | QMessageBox.No)
            if reply == QMessageBox.Yes:
                self.timer_video.stop()
                if self.cap:
                    self.cap.release()
                    self.cap = None
                # 创建进度条和保存线程
                self.progress_bar = ProgressBar(self)
                self.progress_bar.show()
                self.save_thread = SaveVideoThread(
                    self.current_file,
                    self.model,
                    com_text,
                    self.conf,
                    self.iou
                )
                self.save_thread.update_signal.connect(self.update_save_progress)
                self.save_thread.start()
        # 如果是摄像头
        elif self.is_camera_open and self.current_frame is not None:
            # 在保存之前进行检测
            results = self.detect_image(self.current_frame)  # 进行目标检测
            output_img = results['plot_img']  # 获取检测结果图像
            filename = f"camera_frame_{timestamp}.jpg"
            save_path = os.path.join(Config.save_path, filename)
            cv2.imwrite(save_path, output_img)  # 保存带有检测结果的图像
            QMessageBox.information(self, '提示', f'摄像头当前帧已保存!\n文件路径:{save_path}')
        else:
            # 保存图片或批量图片
            if os.path.isfile(self.current_file):
                # 单张图片
                filename = os.path.basename(self.current_file)
                name, ext = os.path.splitext(filename)
                save_path = os.path.join(Config.save_path, f"{name}_detect_result_{timestamp}{ext}")
                # 如果选择了特定目标，则保存仅包含该目标的图像
                if com_text != '全部' and hasattr(self, 'last_results'):
                    # 获取选中的目标索引
                    index = int(com_text.split('_')[-1])
                    cur_img = self.last_results['plot_img']
                    results = self.model(self.current_file, conf=self.conf, iou=self.iou)[0]
                    results.boxes = results.boxes[index:index + 1]
                    cur_img = results.plot()
                    cv2.imwrite(save_path, cur_img)
                else:
                    # 保存所有目标
                    cv2.imwrite(save_path, self.last_results['plot_img'])
                QMessageBox.information(self, '提示', f'图片保存成功!\n文件路径:{save_path}')
            else:
                # 批量图片处理
                img_suffix = ['jpg', 'png', 'jpeg', 'bmp']
                for file_name in os.listdir(self.current_file):
                    if file_name.split('.')[-1].lower() in img_suffix:
                        full_path = os.path.join(self.current_file, file_name)
                        name, ext = os.path.splitext(file_name)
                        save_path = os.path.join(Config.save_path, f"{name}_detect_result_{timestamp}{ext}")
                        # 读取每张图片
                        results = self.model(full_path, conf=self.conf, iou=self.iou)[0]
                        # 只保存选中的目标
                        if com_text != '全部':
                            index = int(com_text.split('_')[-1])
                            results.boxes = results.boxes[index:index + 1]
                        cv2.imwrite(save_path, results.plot())
                QMessageBox.information(self, '提示', f'批量图片保存成功!\n保存路径:{Config.save_path}')
    def update_save_progress(self, current, total):
        """更新保存进度"""
        if not self.progress_bar.isVisible():
            self.save_thread.stop()
            return
        progress = int(current / total * 100)
        self.progress_bar.setValue(current, total, progress)
        if current >= total:
            self.progress_bar.close()
            QMessageBox.information(self, '提示',
                                    f'视频检测结果已保存至：\n{Config.save_path}')
    def process_batch(self):
        """批量处理图片"""
        if self.cap:
            self.cap.release()
            self.cap = None
            self.is_camera_open = False
        directory = QFileDialog.getExistingDirectory(self, "选择图片文件夹", "./")
        if not directory:
            return
        image_files = [f for f in os.listdir(directory)
                       if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
        if not image_files:
            QMessageBox.warning(self, '提示', '所选文件夹中没有图片文件！')
            return
        for filename in image_files:
            file_path = os.path.join(directory, filename)
            self.current_file = file_path
            img = tools.img_cvread(file_path)
            results = self.detect_image(img)
            self.update_ui(results, file_path)
            QApplication.processEvents()
    def close_application(self):
        """关闭应用程序"""
        if self.cap:
            self.cap.release()
        if hasattr(self, 'timer_video') and self.timer_video.isActive():
            self.timer_video.stop()
        self.close()
        QApplication.quit()
# 添加一个新的线程类用于视频保存
class SaveVideoThread(QThread):
    update_signal = pyqtSignal(int, int)
    def __init__(self, path, model, com_text, conf=0.25, iou=0.7):
        super().__init__()
        self.path = path
        self.model = model
        self.com_text = com_text
        self.conf = conf
        self.iou = iou
        self.is_running = True
    def run(self):
        cap = cv2.VideoCapture(self.path)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        size = (int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
                int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)))
        filename = os.path.basename(self.path)
        name, _ = os.path.splitext(filename)
        save_path = os.path.join(Config.save_path, f"{name}_detect_result.avi")
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        out = cv2.VideoWriter(save_path, fourcc, fps, size)
        frame_count = 0
        while cap.isOpened() and self.is_running:
            ret, frame = cap.read()
            if ret:
                results = self.model(frame, conf=self.conf, iou=self.iou)[0]
                # 如果选择了特定目标，只保存该目标
                if self.com_text != '全部':
                    index = int(self.com_text.split('_')[-1])
                    results.boxes = results.boxes[index:index + 1]
                out.write(results.plot())
                frame_count += 1
                self.update_signal.emit(frame_count, total_frames)
            else:
                break
        cap.release()
        out.release()
    def stop(self):
        self.is_running = False
if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
