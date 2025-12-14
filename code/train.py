from ultralytics import YOLO
from sklearn.model_selection import KFold, ParameterGrid
import os, shutil, yaml, torch
# 定义数据集路径和配置文件路径
data_path = 'D:/Vehicle/datasets/vehicle'
config_file = os.path.join(data_path, 'data.yaml')
# 读取原始的 data.yaml 文件内容
with open(config_file, 'r') as f:
    data_config = yaml.safe_load(f)
# 获取所有训练样本路径
train_images_dir = os.path.join(data_config['train'], 'images')
image_files = [os.path.join(train_images_dir, f) for f in os.listdir(train_images_dir) if
               f.endswith(('.jpg', '.png', '.jpeg'))]
# 检查是否有图像文件
if not image_files:
    raise ValueError(f"No image files found in {train_images_dir}")
# 创建一个KFold对象，这里设置为5折交叉验证
kf = KFold(n_splits=5, shuffle=True, random_state=42)
# 定义超参数网格
param_grid = {
    'batch': [4],                      # 批量大小
    'optimizer': ['Adam', 'SGD'],      # 优化器选择
    'lr0': [0.01, 0.03, 0.05],         # 初始学习率
    'weight_decay': [0.001],           # 权重衰减
    'momentum': [0.9],                 # 动量项
    'lrf': [0.01]                      # 学习率最终因子
}
# 创建临时目录用于存储每个fold的数据集
temp_data_path = os.path.join(data_path, 'temp')
os.makedirs(temp_data_path, exist_ok=True)
# 生成所有超参数组合
param_combinations = list(ParameterGrid(param_grid))
best_params = None
best_metrics = {'mAP50': 0.0, 'mAP50-95': 0.0}
for param_idx, params in enumerate(param_combinations):
    print(f"Training with parameter combination {param_idx + 1}/{len(param_combinations)}: {params}")
    fold_metrics = []
    for fold_idx, (train_index, val_index) in enumerate(kf.split(image_files)):
        # 清空临时目录
        for root, dirs, files in os.walk(temp_data_path):
            for file in files:
                os.remove(os.path.join(root, file))
        # 将当前fold的训练集和验证集复制到临时目录
        train_fold_dir = os.path.join(temp_data_path, 'train')
        val_fold_dir = os.path.join(temp_data_path, 'val')
        os.makedirs(os.path.join(train_fold_dir, 'images'), exist_ok=True)
        os.makedirs(os.path.join(val_fold_dir, 'images'), exist_ok=True)
        os.makedirs(os.path.join(train_fold_dir, 'labels'), exist_ok=True)
        os.makedirs(os.path.join(val_fold_dir, 'labels'), exist_ok=True)
        for idx in train_index:
            shutil.copy(image_files[idx], os.path.join(train_fold_dir, 'images'))
            label_name = os.path.splitext(os.path.basename(image_files[idx]))[0] + '.txt'
            label_path = os.path.join(data_config['train'], 'labels', label_name)
            if os.path.exists(label_path):
                shutil.copy(label_path, os.path.join(train_fold_dir, 'labels'))
        for idx in val_index:
            shutil.copy(image_files[idx], os.path.join(val_fold_dir, 'images'))
            label_name = os.path.splitext(os.path.basename(image_files[idx]))[0] + '.txt'
            label_path = os.path.join(data_config['train'], 'labels', label_name)
            if os.path.exists(label_path):
                shutil.copy(label_path, os.path.join(val_fold_dir, 'labels'))
        # 更新临时配置文件
        temp_config_file = os.path.join(temp_data_path, 'data_temp.yaml')
        temp_data_config = {
            'train': train_fold_dir,
            'val': val_fold_dir,
            'nc': data_config['nc'],
            'names': data_config['names']
        }
        with open(temp_config_file, 'w') as f:
            yaml.dump(temp_data_config, f)
        # 加载预训练模型
        model = YOLO("yolov8_EMA.yaml").load("yolov8n.pt")
        # 训练模型
        results = model.train(
            data=temp_config_file,
            epochs=100,                       # 训练轮数
            batch=params['batch'],            # 批量大小
            optimizer=params['optimizer'],    # 优化器选择
            lr0=params['lr0'],                # 初始学习率
            imgsz=[640, 768],                 # 多尺度训练图像尺寸范围
            weight_decay=params['weight_decay'], # 权重衰减
            momentum=params['momentum'],       # 动量项
            lrf=params['lrf'],                 # 学习率最终因子
            cos_lr=True,                     # 启用余弦退火学习率调度
            warmup_epochs=5,                 # Warmup周期
            save=True,                       # 保存检查点
            save_period=20,                  # 每20个epoch保存一次检查点
            patience=25,                     # 早停策略的耐心值
            rect=False,                      # 不使用矩形缩放
            resume=False,                    # 不恢复之前的训练
            amp=True,                        # 启用自动混合精度训练
            workers=4,                       # 数据加载线程数
            plots=True,                      # 绘制训练曲线
            val=True,                        # 在每个epoch结束时进行验证
            mosaic=1.0                       # 启用Mosaic数据增强技术
        )
        # 添加梯度裁剪
        max_grad_norm = 0.1
        for p in model.parameters():
            if p.grad is not None:
                torch.nn.utils.clip_grad_norm_(p, max_grad_norm)
        # 提取验证集的性能指标
        metrics = results.results_dict
        mAP50 = metrics.get('metrics/mAP50(B)', 0.0)
        mAP50_95 = metrics.get('metrics/mAP50-95(B)', 0.0)
        fold_metrics.append({'mAP50': mAP50, 'mAP50-95': mAP50_95})
        print(f'Fold {fold_idx + 1} completed with parameters: {params}, mAP50: {mAP50}, mAP50-95: {mAP50_95}')
    # 计算平均性能指标
    avg_mAP50 = sum(metric['mAP50'] for metric in fold_metrics) / len(fold_metrics)
    avg_mAP50_95 = sum(metric['mAP50-95'] for metric in fold_metrics) / len(fold_metrics)
    print(f'Average metrics for parameter combination {param_idx + 1}: mAP50: {avg_mAP50}, mAP50-95: {avg_mAP50_95}')
    # 更新最佳参数组合
    if avg_mAP50 > best_metrics['mAP50']:
        best_params = params
        best_metrics = {'mAP50': avg_mAP50, 'mAP50-95': avg_mAP50_95}
print(
    f"Best parameter combination: {best_params}, mAP50: {best_metrics['mAP50']}, mAP50-95: {best_metrics['mAP50-95']}")



