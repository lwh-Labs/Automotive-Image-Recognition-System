# 马子哥最帅！   检查标签中无内容的，删除标签及与之对应的图片，  检查标签中缺失数据的项，将缺失数据的一行删除
import os
import pprint
num = 0
list = []
lack_list = []
def detect_empty(folder1,list):
    # 获取两个文件夹中的文件名列表

    for file in os.listdir(folder1):
        filepath = str(folder1) + '/' + file
        if (os.path.getsize(filepath) == 0):
            list.append(filepath)
            continue
        # print(filepath)



def lack(folder1,lack_list):

    for file in os.listdir(folder1):

        filepath = str(folder1) + '/' + file
        # print(filepath)
        with open(filepath, 'r') as file:
            lines = file.readlines()
            for line in lines:
                if (len(line.split(' ')) != 5):
                    lack_list.append(filepath)
                    print(f"{filepath}中的缺失值已被处理")
            lines = [line for line in lines if (len(line.split(' ')) == 5)]


        with open(filepath, 'w') as file:
            file.writelines(lines)

def delete(list):
    for content in list:
        os.unlink(content)  # 删除label文件
        print(f"{content}已删除")
        path = content.split('/')[:-3] + content.split('/')[-3:-2]
        # print(f"path:{path}")
        del_path = ''
        for con in path:
            del_path = del_path + con + '/'
        del_path += 'images/' + content.split('/')[-1].strip('.txt') + '.jpg'
        # print(del_path)
        os.unlink(del_path)  # 删除images文件
        print(f"{del_path}已删除")


# folder_train_labels_path = 'C:/Users/19409/Desktop/大四上综合实训/archive/trafic_data/train/labels'
# folder_valid_labels_path = 'C:/Users/19409/Desktop/大四上综合实训/archive/trafic_data/valid/labels'
paths = ['C:/Users/19409/Desktop/Training/archive/trafic_data/train/labels','C:/Users/19409/Desktop/Training/archive/trafic_data/valid/labels']
test = 'C:/Users/19409/Desktop/Taining/test'
# 调用函数进行比较

if __name__ == "__main__":
    for path in paths:
        print(f"当前处理的是{path}下的内容")
        list = []
        lack_list = []


        detect_empty(path, list)
        delete(list)
        pprint.pprint(f'标签中无内容的是{list}',width=220)

        lack(path, lack_list)
        pprint.pprint(f'标签中有缺失值的是{lack_list}',width=220)







