# 马子哥最帅！  统计标签中各类别车辆的数量  删除在list_todelete中车辆的类别   实现车辆序号的补充前移
import os
import pprint
#C:\Users\19409\Desktop\大四上综合实训\archive\trafic_data\train\images
source1 = 'C:/Users/19409/Desktop/Training/archive/trafic_data/train/labels/'
source2 = 'C:/Users/19409/Desktop/Training/archive/trafic_data/valid/labels/'
source3 = 'C:/Users/19409/Desktop/test/'
list_todelete = [3,8,9,11,12,14,16,20]
dic = {}
def compute_move_list(lists,num_max,dic):

    for i in range(0,num_max + 1):
        num = 0
        for n in lists:
            if i > n:
                num += 1
        dic[i] = num
def process_line(line,dic):
    return str(int(line.split(' ')[0]) - int(dic[int(line.split(' ')[0])])) + str(line.strip(line.split(' ')[0]))

def move(source,dic):
    for file in os.listdir(source):
        filepath = str(source) + file
        # print(filepath)
        with open(filepath, 'r') as file:
            lines = file.readlines()
            lines = [process_line(line, dic) for line in lines]
        with open(filepath, 'w') as file:
            file.writelines(lines)


def checks(source): #  检查是否归一化
    for file in os.listdir(source):
        filepath = str(source) + '/' +file
        with open(filepath, 'r') as f:
            lines = f.readlines()
            for line in lines:
                for i in range(1, 5):
                    if float(line.split(' ')[i]) > 1:
                        return False
    return True

def delete_count(source,list): #  删除需要list_todeleted中的内容
    list_deleted = []
    for file in os.listdir(source):
        Flag = False
        filepath = str(source) + '/' + file
        with open(filepath, 'r') as f:
            lines = f.readlines()
            for line in lines:
                if int(line.split(' ')[0]) in list:
                    Flag = True
                    break
            lines = [line for line in lines if int(line.split(' ')[0]) not in list]

        with open(filepath, 'w') as f:
            f.writelines(lines)
        if Flag:
            list_deleted.append(file)
    return list_deleted

                #
                # for line in lines:
                #     line_num += 1
                #     if (len(line.split(' ')) != 5):
                #         flag = True
                #         del lines[line_num - 1]



def count(source): #  统计标签中各类别的数量
    dic = {}
    for file in os.listdir(source):

        filepath = str(source) + '/' + file
        # print(filepath)
        with open(filepath, 'r') as file:
            lines = file.readlines()
            for line in lines:
                if str(line.split(' ')[0]) in dic:
                    dic[str(line.split(' ')[0])] += 1
                else:
                    dic[str(line.split(' ')[0])] = 1

    return dic

if __name__ == "__main__":
    compute_move_list(list_todelete,20,dic) #  计算待移动list
    #  检查是否归一化
    if checks(source1) and checks(source2):
        print(f"{source1}已经归一化")
    else:
        print(f"{source1}尚未归一化")

    if checks(source2) and checks(source2):
        print(f"{source2}已经归一化")
    else:
        print(f"{source2}尚未归一化")
        #  统计车辆信息
    res1 = count(source1)
    res2 = count(source2)
    res1 = dict(sorted(res1.items(), key=lambda item: item[1], reverse=True))
    res2 = dict(sorted(res2.items(), key=lambda item: item[1], reverse=True))
    pprint.pprint(f"训练集车辆统计如下{res1}", width=170)
    pprint.pprint(f"验证集车辆统计如下{res2}", width=170)
    #  删除label中待删除的部分
    list1 = delete_count(source1, list_todelete)
    list2 = delete_count(source2, list_todelete)
    pprint.pprint(f"训练集中标签部分被删除的是{list(set(list1))}",width=170)
    pprint.pprint(f"验证集中标签部分被删除的是{list(set(list2))}",width=170)
    # 实现删除指定序号后前移
    move(source1, dic)
    print(f"{source1}中的文件已处理完成")
    move(source2,dic)
    print(f"{source2}中的文件已处理完成")
    # 统计车辆信息
    res1 = count(source1)
    res2 = count(source2)
    res1 = dict(sorted(res1.items(), key=lambda item: item[1], reverse=True))
    res2 = dict(sorted(res2.items(), key=lambda item: item[1], reverse=True))
    pprint.pprint(f"训练集车辆统计如下{res1}",width=170)

    pprint.pprint(f"验证集车辆统计如下{res2}",width=170)
    print(len(res1),len(res2))

    source3 = 'C:/Users/19409/Desktop/Training/vehicle/train/labels/'
    # 统计车辆信息
    res1 = count(source1)
    res2 = count(source2)
    res1 = dict(sorted(res1.items(), key=lambda item: item[1], reverse=True))
    res2 = dict(sorted(res2.items(), key=lambda item: item[1], reverse=True))
    pprint.pprint(f"训练集车辆统计如下{res1}",width=170)

    pprint.pprint(f"验证集车辆统计如下{res2}",width=170)
    print(len(res1),len(res2))
