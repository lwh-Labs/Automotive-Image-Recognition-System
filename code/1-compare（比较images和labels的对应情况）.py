#coding=utf-8
# 马子哥最帅！  比较images和labels文件的对应情况，删除多余内容
import os


def compare_folders(folder1, folder2):
    # 获取两个文件夹中的文件名列表
    files1 = set(os.path.splitext(file)[0] for file in os.listdir(folder1))

    # files_list = list(files1)
    # first_element = files_list[0]
    # print(first_element)

    files2 = set(os.path.splitext(file)[0] for file in os.listdir(folder2))
    #
    # files_list = list(files2)
    # first_element = files_list[0]
    # print(first_element)
    # # print(files2)

    # 找出仅存在于第一个文件夹中的文件名
    files_only_in_folder1 = files1 - files2

    # 找出仅存在于第二个文件夹中的文件名
    files_only_in_folder2 = files2 - files1
    size_folder1 = len(files1)
    size_folder2 = len(files2)
    return files_only_in_folder1, files_only_in_folder2, size_folder1, size_folder2


# 指定要比较的两个文件夹路径
folder_train_images_path = 'C:/Users/19409/Desktop/Training/archive/trafic_data/train/images'
folder_train_labels_path = 'C:/Users/19409/Desktop/Training/archive/trafic_data/train/labels'
folder_valid_images_path = 'C:/Users/19409/Desktop/Training/archive/trafic_data/valid/images'
folder_valid_labels_path = 'C:/Users/19409/Desktop/Training/archive/trafic_data/valid/labels'
paths = ['C:/Users/19409/Desktop/Training/archive/trafic_data/train/images','C:/Users/19409/Desktop/Training/archive/trafic_data/train/labels', 'C:/Users/19409/Desktop/大四上综合实训/archive/trafic_data/valid/images','C:/Users/19409/Desktop/大四上综合实训/archive/trafic_data/valid/labels']
# 调用函数进行比较
only_in_folder_train_images, only_in_folder_train_labels, size_train_images, size_train_labels = compare_folders(folder_train_images_path, folder_train_labels_path)
only_in_folder_valid_images, only_in_folder_valid_labels, size_valid_images, size_valid_labels = compare_folders(folder_valid_images_path, folder_valid_labels_path)

if __name__ == "__main__":

    # 打印结果
    print('the details of train_images:')
    size_folder1_files = len(only_in_folder_train_images)
    print(f"folder_train_images size: {size_train_images}")
    print(f"Files only in folder_train_images size: {size_folder1_files}")
    print(f"Files only in train_images:",end='')
    for file in only_in_folder_train_images:
        print(file, end=' ')
    print()
    for file in only_in_folder_train_images:
        path = folder_train_images_path+'/'+file+'.jpg'
        os.unlink(path)
        print(f"{path}已被删除")
    print(end='\n\n')

    print('the details of train_labels:')
    size_folder2_files = len(only_in_folder_train_labels)
    print(f"folder_train_labels size: {size_train_labels}")
    print(f"Files only in folder_train_labels size: {size_folder2_files}")
    print(f"Files only in train_labels:",end='')
    for file in only_in_folder_train_labels:
        print(file, end=' ')
    print()
    for file in only_in_folder_train_labels:
        path = folder_train_labels_path+'/'+file+'.txt'
        os.unlink(path)
        print(f"{path}已被删除")
    print(end='\n\n')

    print('the details of valid_images:')
    size_folder3_files = len(only_in_folder_valid_images)
    print(f"folder_valid_images size: {size_valid_images}")
    print(f"Files only in folder_valid_images size: {size_folder3_files}")
    print(f"Files only in valid_images:", end='')
    for file in only_in_folder_valid_images:
        print(file, end=' ')
    print()
    for file in only_in_folder_valid_images:
        path = folder_valid_images_path + '/' + file + '.jpg'
        os.unlink(path)
        print(f"{path}已被删除")
    print(end='\n\n')

    print('the details of valid_labels:')
    size_folder4_files = len(only_in_folder_valid_labels)
    print(f"folder_valid_labels size: {size_valid_labels}")
    print(f"Files only in folder_valid_labels size: {size_folder4_files}")
    print(f"Files only in valid_labels:", end='')
    for file in only_in_folder_valid_labels:
        print(file, end='')
    print()
    for file in only_in_folder_valid_labels:
        path = folder_valid_labels_path+'/'+file+'.txt'
        os.unlink(path)
        print(f"{path}已被删除")
    print(end='\n\n')
