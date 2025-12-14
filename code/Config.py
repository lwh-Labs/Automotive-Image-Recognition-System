#coding:utf-8

# 图片及视频检测结果保存路径
save_path = 'save_data'

# 使用的模型路径
model_path = 'runs/detect/train18/weights/best.pt'

names = {0: 'ambulance',
         1: 'army vehicle',
         2: 'auto rickshaw',
         3: 'bus',
         4: 'car',
         5: 'garbagevan',
         6: 'human hauler',
         7: 'minivan',
         8: 'motorbike',
         9: 'rickshaw',
         10: 'three wheelers -CNG-',
         11: 'truck'}


CH_names = ['救护车',
            '军用车辆',
            '机动人力车',
            '公交车',
            '小汽车',
            '垃圾车',
            '载人运输车',
            'm小型货车',
            '摩托车',
            '人力车',
            '三轮车',
            '卡车']
