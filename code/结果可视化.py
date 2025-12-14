from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
def plot_results(file1='runs/detect/train15/results.csv',
                 file2='runs/detect/train17/results.csv',
                 file3='runs/detect/train18/results.csv',
                 file4='runs/detect/train21/results.csv',
                 save_dir='results_vs'):
    # 设置保存目录
    save_dir = Path(save_dir)
    save_dir.mkdir(parents=True, exist_ok=True)
    # 定义图例标签列表，自定义每个颜色代表的数据集名称
    labels = ['C3f,EMA', 'C3', 'C2f','C2f,EMA']
    # 收集所有文件路径
    files = [Path(file1), Path(file2), Path(file3),Path(file4)]
    fig, ax = plt.subplots(2, 5, figsize=(12, 6), tight_layout=True)
    ax = ax.ravel()
    # 遍历文件并检查文件是否存在
    for idx, file in enumerate(files):
        if not file.exists():
            print(f'Warning: {file} does not exist, skipping this file.')
            continue  # 如果文件不存在，跳过当前文件
        try:
            # 读取数据
            data = pd.read_csv(file)
            s = [x.strip() for x in data.columns]
            x = data.values[:, 0]
            # 绘制数据
            for i, j in enumerate([1, 2, 3, 4, 5, 8, 9, 10, 6, 7]):
                y = data.values[:, j]
                ax[i].plot(x, y, marker='.', label=labels[idx], linewidth=2, markersize=8)
                ax[i].set_title(s[j], fontsize=12)
        except Exception as e:
            print(f'Warning: Plotting error for {file}: {e}')
    # 添加图例
    ax[1].legend()
    # 保存图像
    fig.savefig(save_dir / '消融实验.png', dpi=200)
    plt.close()
if __name__ == '__main__':
    plot_results(file1='runs/detect/train15/results.csv',
                 file2='runs/detect/train17/results.csv',
                 file3='runs/detect/train18/results.csv',
                 file4='runs/detect/train21/results.csv')
