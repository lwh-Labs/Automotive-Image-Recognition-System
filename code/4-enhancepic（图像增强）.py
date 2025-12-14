# 马子哥最帅！   实现图像增强
import cv2
import os
import numpy as np
from skimage.feature import local_binary_pattern

def image_enhance(image):
    # 图像增强
    enhanced_image = cv2.convertScaleAbs(image, alpha=1.5, beta=20)
    # 保存增强后的图像
    # enhanced_image_path = './test/enhance/' + file
    # print(enhanced_image_path)
    # cv2.imwrite(enhanced_image_path, enhanced_image)
    return enhanced_image
def image_denoised(image):
    # 图像去噪
    # 中值滤波降噪
    # ksize = 3
    # denoised_image = cv2.medianBlur(image, ksize)
    # denoised_image_path = './test/median/' + file
    # cv2.imwrite(denoised_image_path, denoised_image)
    # 高斯滤波降噪
    ksize_gaussian = (3, 3)  # 高斯核的大小，必须是奇数
    sigma = 0  # 高斯核的标准差，设置为0时会根据ksize自动计算
    denoised_gaussian_image = cv2.GaussianBlur(image, ksize_gaussian, sigma)
    # denoised_gaussian_image_path = './test/gaussian/' + file
    # cv2.imwrite(denoised_gaussian_image_path, denoised_gaussian_image)
    return denoised_gaussian_image

def image_sharpen(image):
    #图像锐化
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)  # 转换为RGB格式
    # 定义锐化滤波器（卷积核）
    A = [[0,-1,0],
         [-1,5,-1],
         [0,-1,0]]

    #拉普拉斯锐化
    B = [[0,-1,0],
         [-1,5,-1],
         [0,-1,0]]
    #强锐化
    C = [[-1,-1,-1],
         [-1,9,-1],
         [-1,-1,-1]]
    #轻度锐化
    D = [[1,1,1],
         [1,-7,1],
         [1,1,1]]
    # 应用锐化滤波器
    sharpening_kernel = np.array(B)
    sharpened_image = cv2.filter2D(image_rgb, -1, sharpening_kernel)
    # sharpen_image_path = './test/sharpen/' + '_sharpen' +'.jpg' + file
    # cv2.imwrite(sharpen_image_path, cv2.cvtColor(sharpened_image, cv2.COLOR_RGB2BGR))
    return cv2.cvtColor(sharpened_image, cv2.COLOR_RGB2BGR)
def image_gray(image):
    # 图像分割
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    thresh = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
    thresh_image_path = './test/gray/' + '_thresh' + '.jpg' + file
    cv2.imwrite(thresh_image_path, thresh)


if __name__ == "__main__":

    paths = ['C:/Users/19409/Desktop/Training/archive/trafic_data/train/images', 'C:/Users/19409/Desktop/Training/archive/trafic_data/valid/images']
    # paths = ['../target/train/images1520']
    for path in paths:
        for file in os.listdir(path):
            image_path = str(path) + '/' + file
            # 读取图像
            image = cv2.imread(image_path)
            denoised_image = image_denoised(image)  # 图像降噪
            enhanced_image = image_enhance(denoised_image)  # 图像增强
            sharpen_image = image_sharpen(enhanced_image)  # 图像锐化
            cv2.imwrite(image_path, sharpen_image)
            print(f"{image_path}已处理完成")

