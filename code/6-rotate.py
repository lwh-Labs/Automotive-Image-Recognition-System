import cv2
import numpy as np
import os
import random
import uuid
# 旋转矩阵
def get_rotation_matrix(image, angle, center=None):
    (h, w) = image.shape[:2]
    if center is None:
        center = (w // 2, h // 2)  # 默认旋转中心为图像的中心

    # 生成旋转矩阵
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    return M


# 从 (cx, cy, width, height) 转换为 (x_min, y_min, x_max, y_max)
def convert_cxcywh_to_xyxy(cx, cy, width, height):
    x_min = cx - width / 2
    y_min = cy - height / 2
    x_max = cx + width / 2
    y_max = cy + height / 2
    return (x_min, y_min, x_max, y_max)


# 从 (x_min, y_min, x_max, y_max) 转换为 (cx, cy, width, height)
def convert_xyxy_to_cxcywh(x_min, y_min, x_max, y_max):
    cx = (x_min + x_max) / 2
    cy = (y_min + y_max) / 2
    width = x_max - x_min
    height = y_max - y_min
    return (cx, cy, width, height)


# 旋转边界框
def rotate_bbox(bbox, M, img_shape):
    """
    旋转边界框，返回旋转后的边界框。

    参数：
    - bbox: 边界框坐标 (cx, cy, width, height)。
    - M: 旋转矩阵。
    - img_shape: 原图的尺寸 (height, width)。

    返回：
    - 新的旋转后边界框 (cx, cy, width, height)。
    """
    # 从 (cx, cy, width, height) 转换为 (x_min, y_min, x_max, y_max)
    cx, cy, width, height = bbox
    x_min, y_min, x_max, y_max = convert_cxcywh_to_xyxy(cx, cy, width, height)

    # 获取边界框的四个角
    corners = np.array([[x_min, y_min], [x_min, y_max], [x_max, y_min], [x_max, y_max]], dtype="float32")

    # 旋转角点
    new_corners = cv2.transform(np.array([corners]), M)[0]  # 旋转后得到的四个点

    # 计算旋转后的最小外接矩形
    x_min_rot = np.min(new_corners[:, 0])
    y_min_rot = np.min(new_corners[:, 1])
    x_max_rot = np.max(new_corners[:, 0])
    y_max_rot = np.max(new_corners[:, 1])

    # 从 (x_min, y_min, x_max, y_max) 转换回 (cx, cy, width, height)
    return convert_xyxy_to_cxcywh(x_min_rot, y_min_rot, x_max_rot, y_max_rot)


# 旋转图像并调整标签
def rotate_image_and_labels(image, labels, angle):
    """
    旋转图像并调整标签数据。

    参数：
    - image: 输入图像（numpy数组）。
    - labels: 标签数据，格式为 [(cx, cy, width, height)]。
    - angle: 旋转角度（度）。

    返回：
    - 旋转后的图像（numpy数组）。
    - 旋转后的标签数据（列表）。
    """
    h, w = image.shape[:2]

    # 获取旋转矩阵
    M = get_rotation_matrix(image, angle)

    # 旋转图像
    rotated_image = cv2.warpAffine(image, M, (w, h))

    # 调整标签
    rotated_labels = []
    for label in labels:
        rotated_bbox = rotate_bbox(label, M, (h, w))
        rotated_labels.append(rotated_bbox)

    return rotated_image, rotated_labels

def rotate(source,target,angle,num):
    all_files = os.listdir(source)
    selected_files = random.sample(all_files, num)
    for file in selected_files:
        img_open_path = source + file

        img_save_path = target + 'rotate' +file
        image = cv2.imread(img_open_path)
        h, w = image.shape[:2]
        label_open_path = source.strip('/images/') + '/labels/' + file.strip('.jpg') + '.txt'
        label_save_path = target.strip('/images/') + '/labels/' + 'rotate' + file.strip('.jpg') + '.txt'
        labels = []
        class_list = []
        with open(label_open_path,'r') as file:
            lines = file.readlines()
            for line in lines:
                class_list.append(line.split(' ')[0])
                tup = (float(line.split(' ')[1])*w,float(line.split(' ')[2])*h,float(line.split(' ')[3])*w,float(line.split(' ')[4])*h)
                labels.append(tup)
            print(f"h:{h},w:{w}")
            print(f'labels:{labels}')

        rotated_image, rotated_labels = rotate_image_and_labels(image, labels, angle)
        cv2.imwrite(img_save_path, rotated_image)
        lines_tosave = []
        # 同时遍历两个列表
        for item1, item2 in zip(class_list, rotated_labels):
            # print(item1, item2)
            line = str(item1) + ' ' + str(float(item2[0])/w) + ' ' + str(float(item2[1])/h) + ' ' + str(float(item2[2])/w) + ' ' + str(float(item2[3]/h)) + '\n'
            lines_tosave.append(line)
        lines_tosave = [line for line in lines_tosave if 0 < float(line.split(' ')[1]) <1 and 0 < float(line.split(' ')[2]) <1 and 0 < float(line.split(' ')[3]) <1 and 0 < float(line.split(' ')[4]) <1]
        print(lines_tosave)
        with open(label_save_path,'w') as file:
            file.writelines(lines_tosave)

if __name__ == "__main__":

    source = target = 'C:/Users/19409/Desktop/Training/archive/trafic_data/train/images/'
    source2 = target2 = 'C:/Users/19409/Desktop/Training/archive/trafic_data/valid/images/'
    target1 = '../target/train/images/'
    # 示例代码
    image = cv2.imread('./2.jpg')  # 请替换为实际的图像路径
    labels = [(100, 100, 50, 30), (200, 200, 60, 40)]  # 示例标签数据 (cx, cy, width, height)
    angle = -45  # 旋转45度
    rotate(source,target,angle,540)
    rotate(source2,target2,angle,60)
    # 旋转角度




