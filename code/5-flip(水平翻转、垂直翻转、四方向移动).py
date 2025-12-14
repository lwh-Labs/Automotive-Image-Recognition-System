# 马子哥最帅！
import cv2
import os
import random
import shutil
import uuid
import numpy as np
def process_line_movement(line,tx,ty):
    return str(line.split(' ')[0]) + ' ' + str(float(line.split(' ')[1]) + tx) + ' ' + str(float(line.split(' ')[2]) + ty) + ' ' + str(line.split(' ')[3]) + ' ' + str(line.split(' ')[4])
def movement_image(source, target ,tx, ty, num):
    all_files = os.listdir(source)
    selected_files = random.sample(all_files, num)
    for file in selected_files:
        image_path = source + file
        # 读取图像
        image = cv2.imread(image_path)

        # 获取图像尺寸
        (h, w) = image.shape[:2]
        x = w*tx
        y = h*ty
        # 平移矩阵
        M = np.float32([[1, 0, x], [0, 1, y]])

        # 进行平移
        translated_image = cv2.warpAffine(image, M, (w, h))
        # 保存平移后的图像

        image_save_path = target + 'movement_tx'+str(tx)+'ty'+str(ty) +file
        cv2.imwrite(image_save_path, translated_image)
        label_open_source = source.strip('/images/') + '/labels/' + str(file).strip('.jpg') + '.txt'
        print(f"{image_path}已在水平方向移动{tx}%，在垂直方向移动{ty}%")
        label_save_source = target.strip('/images/') + '/labels/' + 'movement_tx'+str(tx)+'ty' +str(ty)+ str(file).strip('.jpg') + '.txt'
        with open(label_open_source, 'r') as f:
            lines = f.readlines()
            lines = [process_line_movement(line,tx,ty) for line in lines]


            lines = [line for line in lines if 0 < float(line.split(' ')[1]) < 1 and 0 < float(line.split(' ')[2]) < 1]



            # line_num = 0
            # for line in lines:
            #     line_num += 1
            #     if float(line.split(' ')[1]) <0 or float(line.split(' ')[1]) > 1:
            #         print(line.split(' ')[1])
            #         del lines[line_num - 1]



        with open(label_save_source, 'w') as f:
            f.writelines(lines)
            print(f"{label_open_source}标签已处理完成")
def process_line_horizontal(line):
    return str(line.split(' ')[0]) + ' ' + str((1-float(line.split(' ')[1]))) + ' ' + str(line.split(' ')[2]) + ' ' + str(line.split(' ')[3]) + ' ' + str(line.split(' ')[4])
def flip_horizontal(source,target,num):  # 水平翻转
    all_files = os.listdir(source)
    selected_files = random.sample(all_files, num)
    for file in selected_files:
        # print(file)
        image_open_path = source + file
        print(f"{image_open_path}已水平翻转")
        image = cv2.imread(image_open_path)
        # 水平翻转
        horizontal_flip = cv2.flip(image, 1)
        # 保存结果

        image_save_path = target + 'horizontal' +file

        cv2.imwrite(image_save_path, horizontal_flip)
        label_open_source = source.strip('/images/') + '/labels/' + str(file).strip('.jpg') + '.txt'
        label_save_source = target.strip('/images/') + '/labels/' + 'horizontal' + str(file).strip('.jpg') + '.txt'
        with open(label_open_source, 'r') as file:
            lines = file.readlines()
            lines = [process_line_horizontal(line) for line in lines]
        with open(label_save_source, 'w') as file:
            file.writelines(lines)
            print(f"{label_open_source}标签已修改完成")

#垂直翻转
def process_line_vertical(line):
    return str(line.split(' ')[0]) + ' ' + str(line.split(' ')[1]) + ' ' + str(1-float(line.split(' ')[2])) + ' ' + str(line.split(' ')[3]) + ' ' + str(line.split(' ')[4])
def flip_vertical(source,target,num):  # 垂直翻转
    all_files = os.listdir(source)
    selected_files = random.sample(all_files, num)
    for file in selected_files:
        # print(file)
        image_open_path = source + file
        print(f"{image_open_path}已垂直翻转")
        image = cv2.imread(image_open_path)
        # 垂直翻转
        vertical_flip = cv2.flip(image, 0)
        # 保存结果

        image_save_path = target + 'vertical' +file
        # print(image_save_path)
        cv2.imwrite(image_save_path, vertical_flip)
        label_open_source = source.strip('/images/') + '/labels/' + str(file).strip('.jpg') + '.txt'
        label_save_source = target.strip('/images/') + '/labels/' + 'vertical' + str(file).strip('.jpg') + '.txt'
        with open(label_open_source, 'r') as file:
            lines = file.readlines()
            lines = [process_line_vertical(line) for line in lines]
        with open(label_save_source, 'w') as file:
            file.writelines(lines)
            print(f"{label_open_source}标签已修改完成")



#  水平和垂直翻转
def process_line_vertical_horizontal(line):
    return str(line.split(' ')[0]) + ' ' + str(1-float(line.split(' ')[1])) + ' ' + str(1-float(line.split(' ')[2])) + ' ' + str(line.split(' ')[3]) + ' ' + str(line.split(' ')[4])
def flip_vertical_horizontal(source,target,num):  # 垂直翻转
    all_files = os.listdir(source)
    selected_files = random.sample(all_files, num)
    for file in selected_files:
        # print(file)
        image_open_path = source + file
        print(f"{image_open_path}已垂直翻转")
        image = cv2.imread(image_open_path)
        # 垂直翻转
        vertical_flip = cv2.flip(image, -1)
        # 保存结果

        image_save_path = target + 'verticalandhorizontal' +file
        # print(image_save_path)
        cv2.imwrite(image_save_path, vertical_flip)
        label_open_source = source.strip('/images/') + '/labels/' + str(file).strip('.jpg') + '.txt'
        label_save_source = target.strip('/images/') + '/labels/' + 'verticalandhorizontal' + str(file).strip('.jpg') + '.txt'
        with open(label_open_source, 'r') as file:
            lines = file.readlines()
            lines = [process_line_vertical_horizontal(line) for line in lines]
        with open(label_save_source, 'w') as file:
            file.writelines(lines)
            print(f"{label_open_source}标签已修改完成")



source = '../archive/trafic_data/train/images/'
target = '../target/train/images/'
source1 = target1 = 'C:/Users/19409/Desktop/Training/archive/trafic_data/train/images/'
source2 = target2 = 'C:/Users/19409/Desktop/Training/archive/trafic_data/valid/images/'

flip_horizontal(source1,target1,1350)
flip_vertical(source1,target1,324)
flip_vertical_horizontal(source1,target1,324)
movement_image(source1,target1,0.15,0.15,200)
movement_image(source1,target1,-0.15,-0.15,200)

flip_horizontal(source2,target2,150)
flip_vertical(source2,target2,36)
flip_vertical_horizontal(source2,target2,36)
movement_image(source2,target2,0.15,0.15,22)
movement_image(source2,target2,-0.15,-0.15,22)

