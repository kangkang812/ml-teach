# PyTorch

PyTorch 是由 Meta（原 Facebook）开发的开源深度学习框架，以动态计算图、易用性和灵活性著称，是学术界和工业界广泛使用的工具之一

一、核心特性

动态计算图（Eager Execution）计算图随代码执行实时构建并销毁，支持原生 Python 控制流（如 if、for 循环），调试时可直接打印中间变量，对研究和实验友好。
python
运行
import torch
x = torch.tensor([1.0, 2.0], requires_grad=True)
y = x * 2
y.backward(torch.tensor([1.0, 1.0]))  # 动态计算梯度
print(x.grad)  # tensor([2., 4.])
张量（Tensor）与自动求导张量是核心数据结构，支持 CPU/GPU 加速、自动求导（通过 torch.autograd），可与 NumPy 无缝互操作。
模块化设计
torch.nn：提供神经网络层（如 Conv2d、Linear）、损失函数（如 CrossEntropyLoss）。
torch.optim：集成优化器（如 Adam、SGD）。
torch.utils.data：支持自定义数据集（Dataset）和数据加载（DataLoader）。

二、生态与扩展库

领域专用库
计算机视觉：torchvision（含预训练模型、数据集、数据增强工具）。
自然语言处理：transformers（Hugging Face 库，支持 BERT、GPT 等模型）、torchtext（传统 NLP 工具）。
语音与音频：torchaudio（音频处理、语音识别模型）。
部署工具
TorchScript：将动态图转换为静态图，支持序列化和高性能推理。
ONNX：模型格式转换，可部署到 TensorRT、TensorFlow 等平台。
PyTorch Mobile：移动端部署支持



==总结：PyTorch 的优势==
Pythonic 和直观：代码写起来像普通的 Python，学习曲线相对平缓。
强大的 GPU 加速：只需一行代码 (tensor.to('cuda')) 即可将计算转移到 GPU。
活跃的社区：拥有庞大的用户社区和丰富的学习资源。
生产就绪：通过 TorchScript 和 PyTorch Mobile 等工具，可以轻松将模型部署到生产环境或移动端

```python
import random

import torch
torch.cuda.is_available()
print(torch.cuda.is_available())          # True
print(torch.version.cuda)                 # 显示 PyTorch 使用的 CUDA runtime 版本，例如 '12.6'
print(torch.cuda.get_device_name(0))      # 显卡型号，如 'NVIDIA GeForce RTX 3070 Ti'
print(torch.cuda.get_device_capability()) # 计算能力，例如 (8, 6)
```

![](C:\Users\kangw\Desktop\学习资料\images\PyTorch\project_structure.png)

创建新环境，安装pytorch： https://pytorch.org/get-started/locally/



- 花朵数据集

**102类花朵数据集** 总共由 102 种类别的花朵组成，
每个类别数量 40 至 258 不等，如右图所示。


- 下载地址

[https://www.robots.ox.ac.uk/~vgg/data/flowers/102/](https://www.robots.ox.ac.uk/~vgg/data/flowers/102/)

```python
import os
data_path = r'C:\Users\kangw\Desktop\data\jpg'
label_path = os.path.join(data_path, "imagelabels.mat")
```

```python
from scipy.io import loadmat
from collections import Counter
import matplotlib.pyplot as plt

# 读取 labels

labels = loadmat(label_path)['labels'][0]

# 统计频率
counter = Counter(labels)

# 按频率从高到低排序
sorted_items = sorted(counter.items(), key=lambda x: x[1], reverse=True)
x = [str(i[0]) for i in sorted_items]  # 标签名
y = [i[1] for i in sorted_items]       # 频率

# 绘制柱状图
plt.figure(figsize=(10,5))
plt.bar(x, y)
plt.xlabel('Label')
plt.xticks([])
plt.ylabel('Frequency')
plt.title('Label Frequency')
plt.tight_layout()
plt.show()
```

## Coding

### 代码基础

- **torch.utils.data.Dataset**：
  实现读取硬盘中数据，并预处理，返回一个可直接送入模型的样本。

- **torch.utils.data.DataLoader**：
  数据加载器，负责调用 dataset，**组装成 Batch** 形式。

- **torch.nn.Module**：
  神经网络模型基类，`__init__()` 实现层定义，在 `forward` 函数中调用网络层来 **实现神经网络前向传播**。

- **torch.optim.SGD**：
  优化器，负责 **更新（修改）** 神经网络参数。

- **torch.optim.lr_scheduler**：
  学习率调整策略，负责 **更新（修改）** 优化器中学习率。

==todo: 介绍torch.utils.data.Dataset, DataLoader 以及 torch.nn.Module==

```python
import shutil

def my_mkdir(my_dir):
    if not os.path.isdir(my_dir):
        os.makedirs(my_dir)

def move_img(imgs, root_dir, setname):
    data_dir = os.path.join(root_dir, setname)
    my_mkdir(data_dir)
    for idx, path_img in enumerate(imgs):
        print(f"{idx}/{len(imgs)}")
        shutil.copy(path_img, data_dir)
    print(f"{setname} dataset, copy {len(imgs)} images to {data_dir}")
```

```python
# split_flower_dataset.py
import random

# 0. config
random_seed = 20251029
train_ratio = 0.8
valid_ratio = 0.1
test_ratio = 0.1
root_dir = r'D:\Learn\Datasets\flowers102'

# 1. 读取图片路径list, shuffle
data_dir = os.path.join(root_dir, "jpg")
name_imgs = [p for p in os.listdir(data_dir) if p.endswith(".jpg")]
path_imgs = [os.path.join(data_dir, name) for name in name_imgs]
random.seed(random_seed)
random.shuffle(path_imgs)
print(path_imgs[0])

# 2. 划分：根据定出来的 比列 去划分图片路径列表，分成3个列表
train_breakpoints = int(len(path_imgs) * train_ratio)
valid_breakpoints = int(len(path_imgs) * valid_ratio) + train_breakpoints

train_imgs = path_imgs[:train_breakpoints]
valid_imgs = path_imgs[train_breakpoints:valid_breakpoints]
test_imgs = path_imgs[valid_breakpoints:]

# 3. 复制，保存指定文件夹
move_img(train_imgs, root_dir, "train")
move_img(valid_imgs, root_dir, "valid")
move_img(test_imgs, root_dir, "test")
```

```python
from PIL import Image
from torch.utils.data import Dataset, DataLoader


# 这个类一般要自己写，因为需要根据实际数据（路径，文件名）调整
class FlowerDataset(Dataset):
    cls_num = 102
    names = tuple(range(cls_num))

    def __init__(self, root_dir, transform=None):
        """
        :param root_dir:  数据根路径
        :param transform:  预留给预处理
        """

        self.root_dir = root_dir
        self.transform = transform

        self.img_info = [] # [(path, label), ..., ]
        self.label_array = None
        self._get_img_info()


    def __getitem__(self, index):  # 按下标取样， 可索引
        """
        输入标量index，从硬盘中读取数据，并预处理，to Tensor
        :param index:
        :return:
        """

        path_img, label = self.img_info[index]
        img = Image.open(path_img).convert('RGB')

        if self.transform:
            img = self.transform(img)
        return img, label

    def __len__(self): # 知道长度
        if len(self.img_info) == 0:
            raise Exception(f"\ndata dir{self.root_dir} is empty! Please check your dataset!")
        return len(self.img_info)

    def _get_img_info(self):
        # 读取硬盘里的数据 + 标签，存到list里 供__getitem__去使用

        names_imgs = os.listdir(self.root_dir)
        names_imgs = [n for n in names_imgs if n.endswith(".jpg")]

        # 读取mat形式label
        label_file = "imagelabels"
        path_label_file = os.path.join(self.root_dir, '..', label_file)
        label_array = loadmat(path_label_file)['labels'].squeeze()
        self.label_array = label_array

        # 匹配label
        idx_imgs = [int(n[6:11]) for n in names_imgs]


        path_imgs = [os.path.join(self.root_dir, n) for n in names_imgs]

        # 注意索引，注意标签统一
        self.img_info = [(p, int(label_array[idx-1]-1))  for p, idx in zip(path_imgs, idx_imgs)]

# todo: 写完一个模块后需要单独测试
```

```python
test_dataset = FlowerDataset(os.path.join(root_dir, "train"))
print(len(test_dataset))
print(next(iter(test_dataset)))
```

**将当前文件的上级目录添加到 Python 解释器的搜索路径中**

```python
import sys
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # 得到当前py文件所在的目录，不管在哪里运行
sys.path.append(os.path.join(BASE_DIR, '..'))
```

```python
from image_cls.tools.model_trainer import ModelTrainer
from torch import optim, nn
from torchvision.models import resnet18
from torchvision import transforms
from datetime import datetime

device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
          # torch.device 定义设备对象的函数
# flower_train.py  flower数据训练主代码，考验大家都自定义训练的理解
# 0. config
now_time = datetime.now()
time_str = datetime.strftime(now_time, "%m-%d_%H-%M")
log_dir = os.path.join(BASE_DIR, "..", "..", "results", time_str) # 根据config中的创建时间作为文件夹名
if not os.path.exists(log_dir):
    os.makedirs(log_dir)  # 注意：日志和项目分开，数据和项目分开

train_dir = r"D:\Learn\Datasets\flowers102\train"
valid_dir = r"D:\Learn\Datasets\flowers102\valid"
workers = 0

train_bs = 64
valid_bs = 64

lr_init = 0.01
momentum = 0.9
weight_decay = 1e-4
factor = 0.1
milestones = [30, 45]  # 什么时候降学习率
max_epoch = 50

log_interval = 10  # 日志打印了间隔


# 1. 数据
norm_mean = [0.485, 0.456, 0.406] # imagenet 120万张图片统计得来
norm_std = [0.229, 0.224, 0.225]
normTransform = transforms.Normalize(norm_mean, norm_std)

transforms_train = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(256),
    transforms.RandomCrop(224),
    transforms.RandomHorizontalFlip(p=0.5),
    transforms.ToTensor(),
    normTransform]
)

transforms_valid = transforms.Compose(
    [transforms.Resize((224, 224)),
    transforms.ToTensor(),
    normTransform]
)


train_data = FlowerDataset(root_dir=train_dir, transform=transforms_train)
valid_data = FlowerDataset(root_dir=valid_dir, transform=transforms_valid)


# 2. 模型
model = resnet18()
path_state_dict = r"D:\Learn\Datasets\flowers102\pretrained_model\resnet18-f37072fd.pth"
if os.path.exists(path_state_dict):
    pretrained_state_dict = torch.load(path_state_dict, map_location="cuda:0")
    model.load_state_dict(pretrained_state_dict)

# 修改最后一层
num_ftrs = model.fc.in_features
model.fc = nn.Linear(num_ftrs, train_data.cls_num) # 102
model.to(device)

# 3. 损失函数，优化器
loss_f = nn.CrossEntropyLoss()
optimizer = optim.SGD(model.parameters(), lr=lr_init, momentum=momentum, weight_decay=weight_decay)
scheduler = optim.lr_scheduler.MultiStepLR(optimizer, milestones=milestones, gamma=factor)

# 4. 迭代训练
train_loader = DataLoader(train_data, batch_size=train_bs, shuffle=True, num_workers=workers)
valid_loader = DataLoader(valid_data, batch_size=valid_bs, shuffle=False, num_workers=workers)

loss_rec = {"train":[], "valid":[]}
acc_rec = {"train":[], "valid":[]}
best_acc, best_epoch = 0, 0

for epoch in range(max_epoch):
    # dataloader

    # train
    loss_train, acc_train, mat_train, path_error_train = ModelTrainer.train(train_loader, model, loss_f, optimizer, epoch, device, log_interval, max_epoch)


    # valid
    loss_valid, acc_valid, mat_valid, path_error_valid = ModelTrainer.valid(valid_loader, model, loss_f, device)

    print(
    "Epoch[{:<3d}/{:<3d}] Train Acc:{:.2%} Valid Acc:{:.2%} "
    "Train loss:{:.4f} Valid loss:{:.4f} LR:{:.6f}".format(
        epoch + 1,
        max_epoch,
        acc_train,
        acc_valid,
        loss_train,
        loss_valid,
        optimizer.param_groups[0]["lr"]
    )
)

    # 学习率更新
    scheduler.step()

    # 模型保存
    # 保存模型
    if best_acc < acc_valid or epoch == max_epoch - 1:
        best_epoch = epoch if best_acc < acc_valid else best_epoch
        best_acc = acc_valid if best_acc < acc_valid else best_acc

        checkpoint = {
            "model_state_dict": model.state_dict(),
            "optimizer_state_dict": optimizer.state_dict(),
            "epoch": epoch,
            "best_acc": best_acc
        }

        pkl_name = (
            "checkpoint_{}.pkl".format(epoch)
            if epoch == max_epoch - 1
            else "checkpoint_best.pkl"
        )

        path_checkpoint = os.path.join(log_dir, pkl_name)
        torch.save(checkpoint, path_checkpoint)
```

==分类任务的模型评价指标==：
1.正确率（Accuracy）：衡量模型在整个数据集分类正确的比列
2.召回率（Recall）：真实为该样本中，找回了多少
3.精确度：（Precision）：预测（判别）为该类的样本里，正确大的有多少

混淆矩阵：观察分类结果N*N，N表示类别数量，行表示真实类别，列表示预测类别



==模型选择==

模型应该选择泛化性能好的，低方差，同时偏差也要小

误差可分解为：误差 = 偏差 + 方差 + 噪声

偏差衡量 学习算法本身拟合数据的能力，模型的预测和真实结果的偏离程度
方差衡量 刻画数据扰动造成的影响，同样的训练集变动所导致的学习性能变化
噪声 表达任何学习算法所能达到的泛化误差的最小值（下界）

## 常用CNN

### VGG, ResNet，SENet

==VGG==：2个3 * 3卷积核堆叠，和单个5 * 5看的像素范围(感受野）一致，但是更省参数，一个需要18个参数，一个需要25个参数

![对比卷积核](images/vgg.png)

结构： 5个池化层，224 / （2**5） --> 7

![vgg-16结构](images/vgg2.png)

==ResNet==：采用残差模块，让梯度更好回传,恒等映射使得梯度畅通无阻从后向前传播，使得ResNet结构可扩展到上千层

![Residual learning](images/resnet.png)

==残差结构堆叠两种方式==：

Basic: 两个3*3卷积堆叠

Bottleneck: 利用1 * 1卷积减少计算量, 第一个1 * 1下降1/4通道数，第二个1*1提升4倍通道数

![残差单元](images/resnet2.png)

ResNet模型结构： FLOPs = Floating Point Operations(浮点数运算次数）， 表示模型在一次前向推理中，需要执行多少次浮点数加减乘除运算，衡量模型计算复杂度的一个指标

![resnet模型结构](images/resnet3.png)

图片里模型的组织方式，可联想到代码的实现方式

==SENe==t：对CNN特征图进行Scale，不改变CNN结构，即插即用; 注意它不是一个新的CNN网络结构，它是嵌入其他网络结构的模块

1. Squeeze: 压缩特征图至向量形式
2. Excitation：两个全连接层对特征向量进行映射变换
3. Scale：将得到的权重向量与通道的乘法，值越大说明更关注这个通道，值越小说明不关注这个通道

![SENet结构](images/senet.png)

Squeeze操作：采用全局池化，即压缩H和W至1*1，利用1个像素来表示1个通道

Excitation：第一个全连接层的激活函数是ReLU，有个重要的参数是reduction ratio r，用来控制第一个全连接层的神经元个数，这就是squeeze（挤压）发生的地方， 因为此层的神经元数明显少于做完平均池化后的通道数量，通常r是16，表示神经元的数量是通道数量的16分之一，这是全局平均池化后的低维向量表示（即嵌入）。这个瓶颈块迫使SE块学习特征组合的一般形式。

第二个全连接会恢复神经元的数量，和全局池化后的通道数一致，用Sigmoid激活函数

![SENet结构细节](images/senet2.png)

深度学习中经常引入一些技巧（trick）：

1. 引入0--1范围内的控制信号

在LSTM、GRU 这样的循环神经网络，会使用很多 Sigmoid 函数 输出 0 到 1 之间的值，作为一种“控制开关”。这些值并不是人工指定的，而是网络通过训练自动学出来的权重结果，用来控制信息的流动：
- 当输出接近 1 时，代表“要保留”或“要记住”当前的信息。
- 当输出接近 0 时，代表“要忘记”或“忽略”这部分信息。
可以理解为：网络在学习一个记忆的门，决定哪些特征有用，哪些特征没有用。

例如：
- LSTM 的“遗忘门（forget gate）”控制旧信息保留多少
- “输入门（input gate）”控制新信息写入多少
- “输出门（output gate）”控制当前状态输出多少

这些门的值都在 0–1 之间，是模型内部自动调节的结果

2. BN的alpha，beta

批量归一化（BN）是一种让网络训练更稳定、更快收敛的技巧。
BN 的主要思路是：先把每一层的输出调整到“分布稳定”的状态（均值约为 0，方差约为 1），然后再允许模型自己重新伸缩与平移输出分布。

两个参数：
- α（有时记作 γ，scale）：控制拉伸幅度，类似“调整方差”
- β（bias）：控制平移幅度，类似“调整均值”

BN 不只是归一化，而是先归一化，再给网络一个机会“恢复”它想要的分布

SENet如何嵌入：

![SE-Resnet块](images/senet3.png)

### 输入尺寸选择

1. 让数据适应模型
2. 修改模型适应数据
3. 划分Patch，分别处理，如遥感影像，数字病理图像。

方法一：让数据适应模型

直接将图像缩放/裁剪到模型要求的输入尺寸，常见的尺寸如基于ImageNet设计的如224 * 224系列，基于Cifar设计的32 * 32系列

方法二：修改模型适应数据

修改分辨率下降的地方，以改变模型对输入尺寸的要求
- 删除一个Pooling，使224 * 224 变为可接收 112 * 112
- 增加一个Pooling，使224 * 224 变为可接收 448 * 448
- 卷积步长stride = 2的， 改为 stride = 1，使输入可变为112 * 112
- 卷积步长stride = 1的，改为stride = 2，使输入可变为448 * 448
- 自行设计卷积核大小，stride，池化层数量 （不推荐）

![vgg-net](images/vgg3.png)

方法三：划分Patch，分别处理，如遥感影响，数字病理图像

![patch方法1](images/patch1.png)

![patch方法2](images/patch2.png)

### nn.Module

**torch.nn**

* **nn.Parameter**
  张量子类，表示可学习参数，如 **weight, bias**

* **nn.Module**
  所有网络层基类，管理网络属性

* **nn.functional**
  函数具体实现，如卷积、池化、激活函数等

nn.Module

- parameters: 存储管理nn.Parameter类
- modules: 存储管理nn.Module类
- buffers: 存储管理缓冲属性，如BN层中的running_mean

```python
"""
ResNet18
 ├── layer0 (Sequential)
 │    ├── Conv2d
 │    ├── BatchNorm2d
 │    └── ReLU
 ├── layer1 (Sequential)
 │    ├── BasicBlock1
 │    │    ├── Conv2d
 │    │    ├── BatchNorm2d
 │    │    ├── Conv2d
 │    │    └── BatchNorm2d
 │    └── BasicBlock2
 │         ├── Conv2d
 │         ├── BatchNorm2d
 │         ├── Conv2d
 │         └── BatchNorm2d
 ...
 └── fc (Linear)
 """

import torch.nn as nn
import torch

# 残差块 BasicBlock 也是一个 nn.Module
class BasicBlock(nn.Module):
    def __init__(self, in_channels, out_channels, stride=1):
        super().__init__()
        self.conv1 = nn.Conv2d(in_channels, out_channels, 3, stride, 1, bias=False)
        self.bn1 = nn.BatchNorm2d(out_channels)
        self.conv2 = nn.Conv2d(out_channels, out_channels, 3, 1, 1, bias=False)
        self.bn2 = nn.BatchNorm2d(out_channels)

        # 如果尺寸不一致，用1x1卷积调整
        self.shortcut = nn.Sequential()
        if stride != 1 or in_channels != out_channels:
            self.shortcut = nn.Sequential(
                nn.Conv2d(in_channels, out_channels, 1, stride, bias=False),
                nn.BatchNorm2d(out_channels)
            )

    def forward(self, x):
        out = torch.relu(self.bn1(self.conv1(x)))
        out = self.bn2(self.conv2(out))
        out += self.shortcut(x)
        return torch.relu(out)

# ResNet 主体（嵌套多个 Block）
class ResNet18(nn.Module):
    def __init__(self, num_classes=1000):
        super().__init__()
        self.layer0 = nn.Sequential(
            nn.Conv2d(3, 64, 7, 2, 3, bias=False),
            nn.BatchNorm2d(64),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(3, 2, 1)
        )
        # 每个 layer 都是由多个 BasicBlock 构成的 nn.Sequential
        self.layer1 = nn.Sequential(
            BasicBlock(64, 64),
            BasicBlock(64, 64)
        )
        self.layer2 = nn.Sequential(
            BasicBlock(64, 128, stride=2),
            BasicBlock(128, 128)
        )
        self.layer3 = nn.Sequential(
            BasicBlock(128, 256, stride=2),
            BasicBlock(256, 256)
        )
        self.layer4 = nn.Sequential(
            BasicBlock(256, 512, stride=2),
            BasicBlock(512, 512)
        )
        self.avgpool = nn.AdaptiveAvgPool2d((1, 1))
        self.fc = nn.Linear(512, num_classes)

    def forward(self, x):
        x = self.layer0(x)
        x = self.layer1(x)
        x = self.layer2(x)
        x = self.layer3(x)
        x = self.layer4(x)
        x = self.avgpool(x)
        x = torch.flatten(x, 1)
        x = self.fc(x)
        return x

net = ResNet18()
print(net)
```

```python
# 模型的参数都保存在各个子 module（即子层）中，但是：不需要手动到每个子 module 里去找，因为 nn.Module 已经帮你把所有子模块的参数都「递归收集」好了。

for name, param in net.named_parameters():
    print(name, param.shape)
```

```python
# OrderedDict是什么： 哈希表 + 双向链表，维护插入顺序

from collections import OrderedDict

d1 = dict()
d2 = OrderedDict()

for k in ['a', 'b', 'c']:
    d1[k] = k.upper()
    d2[k] = k.upper()

print(d1)  # {'a': 'A', 'b': 'B', 'c': 'C'}
print(d2)  # OrderedDict([('a', 'A'), ('b', 'B'), ('c', 'C')])

#
d2.move_to_end('a')
print(d2)
# OrderedDict([('b', 'B'), ('c', 'C'), ('a', 'A')])

d2.popitem(last=False)
print(d2)
# OrderedDict([('c', 'C'), ('a', 'A')])
```

OrderedDict 最常被拿来出的算法面试题就是 LRU Cache（最近最少使用缓存）

设计一个数据结构，支持以下操作：

- get(key)：若 key 存在于缓存中，则返回对应的值，否则返回 -1

- put(key, value)：若缓存容量未满，则写入；若已满，则移除最久未使用的项

要求：

- 两个操作都必须是 O(1) 时间复杂度

- 缓存容量固定为 capacity

PyTorch 在 nn.Module 里用 OrderedDict 存层（submodules、parameters、buffers），
是为了保持注册顺序，从而在：模型打印 (print(model)), forward() 自动展开,state_dict() 保存/加载等操作时，行为一致、可预测。

nn.Module总结
- 一个Module可以包含多个子module
- 一个module相当于一个运算，必须实现forward()函数
- 每个module都有8个字典管理它的属性

## 提升模型指标的技巧（涨点技巧）

### 数据增强

数据增强指通过图像处理方法对训练集数据进行丰富化，类似高考模拟题，从真题中寻找规律

注意：
1. 丰富化，不做无意义的增强
2. 实现上，不是真的在磁盘里扩展数据增强后的图片，而是在线做数据增强，对训练来说，每个轮次会看到不一样的图片

```python
- PyTorch.Transforms的方法
1. 裁剪--Crop
* 中心裁剪：transforms.CenterCrop
* 随机裁剪：transforms.RandomCrop
* 随机长宽比裁剪：transforms.RandomResizedCrop
* 上下左右中心裁剪：transforms.FiveCrop
* 上下左右中心裁剪后翻转：transforms.TenCrop

2. 翻转和旋转--Flip and Rotation
* 依概率p水平翻转：transforms.RandomHorizontalFilp(p=0.5)
* 依概率p垂直翻转：transforms.RandomVerticalFlip(p=0.5)
* 随机旋转：transforms.RandomRotation

3. 图像变换
* resize: transforms.Resize
* 标准化：transforms.Normalize
* 转化为tensor，并归一化至[0-1]: transforms.ToTensor
* 填充：transforms.Pad
* 修改亮度，对比度和饱和度：transforms.ColorJitter
* 转灰度图：transforms.Grayscale
* 线性变换：transforms.LinearTransformation
* 仿射变换：transforms.RandomAffine
* 依概率p转化为灰度图：transforms.RandomGrayscale
* 将数据转换为PIL Image: transforms.ToPILImage
* transforms.Lambda: 应用用户定义的lambda

4. 对transforms操作，使数据增强更灵活
* transforms.RandomChoice(transforms),从给定的一系列transforms中选一个进行操作
* transforms.RandomApply(transforms, p=0.5), 给一个transform加上概率，依概率进行操作
* transforms.RandomOrder, 将transforms中的操作随机打乱

数据增强使用原则：让训练集逼近验证集，测试集
```

### Mixup

从经验风险最小化方法（Empirical Risk Minimization, ERM)角度思考，发现问题：

1. 网络倾向于记忆训练样本，而不是泛化；
2. 难以抵御分布外样本，如肉眼感官没有区别的对抗样本

之后提出使用邻域风险最小化原则（Vicinal Risk Minimization, VRM)来解决上述问题，具体操作方法成为Mixup

简单理解：网络只学会记住了训练集的图像，在新图片（测试集）或者图片本身被修改几个像素，模型容易被骗。于是提出了改进思路：让模型在训练样本附近的区域学习

附近区域的构造方式：Mixup（两张图像，两个标签混在一起）



==Mixup: 将两张图片按比例混合在一起得到新图片，从而扩充数据丰富度==

x' = λ * x1 + (1-λ) * x2

y' = λ * y1 + (1-λ) * y2

(x1, y1) 和 (x2, y2)从训练集里随机抽取，λ在0到1之间，从Beta分布中随机采样，Beta分布：有两个参数alpha和beta控制分布，alpha=beta=1均匀分布; alpha, beta < 1弱混合; alpha, beta > 1强混合

### Label Smoothing

标签平滑：传统的One-hot编码存在问题 -- 过度自信，导致过拟合

传统的One-hot编码存在问题--过度自信，导致过拟合

提出标签平滑，把One-hot中概率为1的那一项进行衰减，避免过度自信，衰减的那部分confidence平均分到其它的每一个类别中

举例：4分类任务，Label = (0, 1, 0, 0)

Label Smoothing = (0.001/3, 1-0.001, 0.001/3, 0.001/3) = (0.00033, 0.999, 0.00033, 0.00033), 参数smoothing，真实类别的权重为1 - smoothing, 其余类别权重为 (1 - smoothing) / (k-1)

回看交叉熵（Cross Entropy）：H(q,p)衡量两个概率分布之间的差异。H(q,p)的物理意义计算P分布与Q分布的距离。P分布越接近Q分布，函数值越低。

$$
H(q, p) = - \sum_{k=1}^{K} q_k \log(p_k)
$$

注意：之前用one-hot编码时，除了真实类别是1，其余都是0，导致在算交叉熵损失时，不会严格按照公式计算，所以标签平滑其实是要自己实现损失函数



### 不平衡数据集

==长尾分布==

长尾效应：源自统计学概念，其中头和尾两个统计学名词，突起部分叫头，两边相对平缓的部分叫尾

二八法则就是典型的长尾效应，20%的品牌占据了80%的市场

长尾分布：真实世界的物体类别是符合长尾分布的，数据均衡

针对数据不均衡问题，可通过采样方法改善。 简单想法：过采样（样本少的多采几次），欠采样（样本多的少采样几次），效果一般

#### PB Sampling

progressively-balanced sampling（渐进式采样策略）：采样权重随着Epoch的增加渐进式的变化，从原始分布逐渐变为分类均衡

![渐进式采样效果](./images/pb_sampling1.png)

**目标**：有效提升不均衡分类精度

---

定义:

- $ p_j $：第 $ j $ 类采样概率
- $ n_j $：第 $ j $ 类样本数量
- $ C $：类别数
- $ q $：超参数，用于控制概率 $ p_j $，取值范围 $[0, 1]$
- $ t, T $：第 $ t $ 个 Epoch，$ T $ 表示总共有多少个 Epoch

---

公式:

$$
p_j = \frac{n_j^q}{\sum_{i=1}^{C} n_i^q}
\tag{1}
$$

$$
p_j^{PB}(t) = (1 - \frac{t}{T})p_j^{IB} + \frac{t}{T}p_j^{CB}
\tag{2}
$$

---

各策略说明:

- $ p_j^{IB} $：当公式（1）的 $ q $ 取 **1** 时得到的策略；样本多，采样概率高（**原始分布**）
- $ p_j^{CB} $：当公式（1）的 $ q $ 取 **0** 时得到的策略；所有 $ p_j $ 相等，即 $ 1/C $（**均衡分布**）
- $ p_j^{PB}(t) $：是从原始分布逐步过渡到均衡分布的策略。公式（2）表示：
  - 训练初期主要按原始分布采样；
  - 随着 $ t $ 增加，逐渐趋向于均衡采样。

---

直观理解:

- 当 $ t = 0 $：完全按照原始数据分布采样；
- 当 $ t = T $：完全按照均衡分布采样；
- 随着训练的进行，模型从“依赖样本量”逐渐转向“平衡各类样本”的学习。

#### PBSampling 实现

1. 数据收集 -> Img, Label
2. 数据划分 -> tran, valid, test
3. 数据读取 -> DataLoader
   - DataLoader
      - Sampler -> Index
      - DataSet -> Img, Label
4. 数据预处理 -> transforms


数据读取：
1. 读哪些数据？  Sampler输出的Index
2. 从哪读数据？  Dataset中的data_dir
3. 怎么读数据？  Dataset中的getitem

![数据读取流程](./images/data_flow.png)

##### DataLoader

==torch.utils.data.Sampler: 抽象基类，定义了__iter__()和__len__(), 子类必须实现它们，以完成对数据集的采样策略。 其中__iter__()是实现采样策略的，__len__()是定义采样数量==。

torch.utils.data.WeightedRandomSampler: 自定义样本采样权重的Sampler。
- weights(序列) -- 权重序列，不一定要加起来等于1
- num_samples(int) -- 采样数量

weights需要一个序列，为每一个样本设定被采样的权重，不是为每一个类别设置采样权重。

##### Coding

1. CifarLTDataset 构建：cifar_longtail.py

https://www.cs.toronto.edu/~kriz/cifar.html

2. 32*32模型：
- https://github.com/kuangliu/pytorch-cifar
- https://github.com/akamaster/pytorch_resnet_cifar10

3. ProgressiveSampler 类：实现接收epoch数生成sampler（WeightedRandomSampler）

4. 配置与训练：cifar_train.py cifar_config.py

## 文本预处理与分类模型

- 自然语言处理（NLP）简介
- 预处理文本输入，将其转换为数值输入
- 构建简单的文本分类模型，为更复杂的Transformer模型做好准备

### 准备文本数据

文本数据的障碍：输入并非数值型数据，需要将文字转化为张量，文本的数值可以通过多种方式构建：

1.将输入内容分割成一系列字符，并未每个字符分配一个唯一的索引

2.构建基于单词的表示：首先将句子按空格和标点符号拆分，然后及那个每个单词映射到唯一的数字表示

两种都有用，所有文本预处理都会包含一个分割步骤，即将文本分割成称为“词元”的小单元。

#### 字母和词的分词

```python
import regex asre #regex库的核心功能与标准库re一致，都是用来处理正则表达式（字符串模式匹配、查找、替换、分割等）但它提供了更多高级特性

def split_chars(text):
	return re.findall(r".",text)
	
#re.findall（r".",text）的作用是：在字符串text中，查找并返回所有能匹配正则表达式r"."的字符，最终以列表式返回。
#其中，正则表达式r"."是一个特殊元字符，默认情况下（不开启DOTALL模式时），它匹配 除换行符\n 之外的任意单个字符

```

```python
chars = split_chars("The quick brown fox jumps over the lazy dog")
chars[:12]
```

```python
# [\w]+" 正则表达式会匹配连续的非空白字符，并且 "[.,!?;]"能够匹配括号内的标点符号。可以将两者结合起来，得到一个能够将每个单词和标点符号拆分成一个标记的正则表达式：

def split_words(text):
    return re.findall(r"[\w]+|[.,!?;]", text)
```

```python
split_words("The quick brown fox jumped over the dog.")
```

分词（splitting）将从一个完整的字符串转换为一个词元序列（token sequence），但仍然需要把这些字符串词元 转换成数值输入（numeric inputs）。目前最常见的方法是为每个词元分配一个唯一的整数索引（integer index），这种过程通常称为输入索引化（indexing our input）。

这种表示方法具有灵活且可逆的特性，能广泛应用于各种建模方式。之后，可以在决定如何将这些词源索引（token indices）映射到模型可接收的 潜在空间（latent space）中。

对于字符级token，可以使用ASCLL查询来建立索引——例如，ord（“A”）—>65、ord（“z”）—>122.但这种方法在涉及非英文是扩展性极差——Unicode标准包含超过一百万个字符！更稳健的技术是基于训练数据中的特定token来构建索引映射，这种在自然语言处理中称为“词汇表”的技术，其优势在于能等同适用于单词级和字符级token的处理

```python
vocabulary = {
    "[UNK]": 0,
    "the": 1,
    "quick": 2,
    "brown": 3,
    "fox": 4,
    "jumped": 5,
    "over": 6,
    "dog": 7,
    ".": 8,
}
words = split_words("The quick brown fox jumped over the lazy dog.")
indices = [vocabulary.get(word, 0) for word in words]

indices
```

UNK：代表一个词汇表未知的tioken，处理所有输入，即使这个tiken只出现了测试集

很多句子非常相似（几乎一样），只有字母的大小写，有没有引号，缩写区别或者简体繁体的区别，但是模型并不知道他们没有什么区别，所以需要对文本做标准化避免几乎相同的句子编码差异，不要让模型去处理相同句子的不同表示

标准化操作：转小写，去除标点符号，繁体转简体

文本预处理的三个截断：

1.Standardization（标准化）——对输入文本进行基本的文本到文本的规范化转化。

2.Splitting（分词）——将文本切分为由词元（token）组成大的序列。

3.Indexing（索引化）——使用词汇表（vocabulary）将词元映射为索引。

==文本   --> 标准化文本—>词元—>词元索引==

人们通常把这个过程称为tokenization（词元化），而把"将文本映射为词元索引序列的对象"称为tokenizer（分词器）。

```python
# character-level 分词器
class CharTokenizer:
    def __init__(self, vocabulary):
        self.vocabulary = vocabulary
        self.unk_id = vocabulary["[UNK]"]

    def standardize(self, inputs):
        return inputs.lower()

    def split(self, inputs):
        return re.findall(r".", inputs)

    def index(self, tokens):
        return [self.vocabulary.get(t, self.unk_id) for t in tokens]

    def __call__(self, inputs):
        inputs = self.standardize(inputs)
        tokens = self.split(inputs)
        indices = self.index(tokens)
        return indices
```

在使用这一方法之前，还需要编写一个函数，用于根据输入文本构建词元（token）词表。

与其简单的把所有字符都映射到唯一的索引上，更希望能限制词表的大小，只保留输入数据中最常见的词元。

当进入模型构建阶段时，限制词表大小将称为控制模型参数数量的重要手段

==补充：==

`import collections` 导入的是 Python 标准库中的 **`collections` 模块**，它提供了一系列增强版的容器数据类型，用于补充 Python 内置的 `list`、`dict`、`tuple`、`set` 等基础容器，方便处理更复杂的数据结构场景。

主要作用：

`collections` 模块提供了多种常用的工具类，解决了基础容器的一些局限性，常见功能包括：

1. **`defaultdict`**：带默认值的字典。当访问不存在的键时，会自动生成一个默认值（无需手动判断键是否存在），例如：

   python运行

   ```python
   from collections import defaultdict
   d = defaultdict(int)  # 默认值为 0
   d['a'] += 1  # 无需先判断 'a' 是否存在，直接操作
   ```

   

2. **`Counter`**：用于计数的工具，可快速统计可迭代对象中元素的出现次数，例如：

   python运行

   ```python
   from collections import Counter
   words = ['a', 'b', 'a', 'c', 'a']
   count = Counter(words)  # 结果：Counter({'a': 3, 'b': 1, 'c': 1})
   count.most_common(2)  # 获取出现次数最多的前2个元素：[('a', 3), ('b', 1)]
   ```

3. **`deque`**：双端队列（double-ended queue），支持高效的两端插入 / 删除操作（时间复杂度 O (1)），比列表（`list`）在首尾操作更高效，例如：

   python运行

   ```python
   from collections import deque
   q = deque([1, 2, 3])
   q.append(4)  # 尾部添加：deque([1,2,3,4])
   q.popleft()  # 头部删除：返回 1，结果 deque([2,3,4])
   ```

4. **`namedtuple`**：带字段名的元组，可通过名称访问元素，比普通元组更具可读性，例如：

   python运行

   ```python
   from collections import namedtuple
   Point = namedtuple('Point', ['x', 'y'])  # 定义一个包含 x、y 字段的元组类型
   p = Point(1, 2)
   print(p.x)  # 1（通过名称访问，比 p[0] 更清晰）
   ```

5. **其他工具**：如 `OrderedDict`（保持插入顺序的字典，Python 3.7+ 后普通 `dict` 也支持此功能，但仍有额外方法）、`ChainMap`（合并多个字典，可视为一个整体访问）等。

```python
import collections

def compute_char_vocabulary(inputs, max_size):
    char_counts = collections.Counter()
    for x in inputs:
        x = x.lower()
        tokens = re.findall(r".", x)
        char_counts.update(tokens)

    vocabulary = ["[UNK]"]
    most_common = char_counts.most_common(max_size - len(vocabulary))
    for token, count in most_common:
        vocabulary.append(token)
    return dict((token, i) for i, token in enumerate(vocabulary))
```

```python
# 建立一个 word-level 分词器（tokenizer) , 只需要改分割的规则
class WordTokenizer:
    def __init__(self, vocabulary):
        self.vocabulary = vocabulary
        self.unk_id = vocabulary["[UNK]"]

    def standardize(self, inputs):
        return inputs.lower()

    def split(self, inputs):
        return re.findall(r"[\w]+|[.,!?;]", inputs) #查询一个或者多个连续的字母或者 那些符号 并返回子串

    def index(self, tokens):
        return [self.vocabulary.get(t, self.unk_id) for t in tokens]#将t转化为词汇表中的索引

    def __call__(self, inputs):
        inputs = self.standardize(inputs)
        tokens = self.split(inputs)
        indices = self.index(tokens)
        return indices
```

![keras和它的后端](./images/RNN/keras.png)

```python
import keras
from keras.datasets import mnist

(train_images, train_labels), (test_images, test_labels) = mnist.load_data()
```

```python
model = keras.Sequential([
    keras.Input(shape=(28, 28, 1)),
    keras.layers.Conv2D(filters=64, kernel_size=3, activation="relu"),
    keras.layers.MaxPooling2D(pool_size=2),
    keras.layers.Conv2D(filters=128, kernel_size=3, activation="relu"),
    keras.layers.MaxPooling2D(pool_size=2),
    keras.layers.Conv2D(filters=256, kernel_size=3, activation="relu"),
    keras.layers.GlobalAveragePooling2D(),
    keras.layers.Dense(units=10)
])
```

```python
model.summary()
```

```python
train_images = train_images.reshape((60000, 28, 28, 1))
train_images = train_images.astype("float32") / 255
test_images = test_images.reshape((10000, 28, 28, 1))
test_images = test_images.astype("float32") / 255
```

```python
model.compile(optimizer="adam", loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True), metrics=["accuracy"])
model.fit(train_images, train_labels, epochs=5, batch_size=64)
```

```pyhton
model.evaluate(test_images, test_labels)
```

```python
# 自定义分词器 用于现实中的文本输入


filename = keras.utils.get_file(
    origin="https://www.gutenberg.org/files/2701/old/moby10b.txt",
)
moby_dick = list(open(filename, "r"))

vocabulary = compute_char_vocabulary(moby_dick, max_size=100)
char_tokenizer = CharTokenizer(vocabulary)
```

```
print("Vocabulary length: ", )
```

```
print("Vocabulary length:", len(vocabulary))
print("Vocabulary start:", list(vocabulary.keys())[:10])
print("Vocabulary end:", list(vocabulary.keys())[-10:])
print("Line length:", len(char_tokenizer( "Call me Ishmael. Some years ago--never mind how long precisely.")))
```

```
vocabulary = compute_word_vocabulary(moby_dick, max_size=2_000)
word_tokenizer = WordTokenizer(vocabulary)
```

```
print("Vocabulary length:", len(vocabulary))
print("Vocabulary start:", list(vocabulary.keys())[:5])
print("Vocabulary end:", list(vocabulary.keys())[-5:])
print("Line length:", len(word_tokenizer("Call me Ishmael. Some years ago--never mind how long precisely.")))
```

已经可以看到两种分词（tokenization）方法的优缺点。字符级分词器（character-level-tokenizer）只需要64个词汇项就能覆盖整本书，但是会把每个输入编码成非常厂的序列。词级分词器（word-level tokenizer）很快就能填满一个包含2000个词的词表（如果想覆盖整本数种出现的所有词汇，你需要一个包含170000个词的词典！）但词级分词器输出的序列会短很多。

随着机器学习实践者使用越来越多的数据和参数来扩大模型的规模，词级分词和字符级分词各自的缺陷也逐渐显现。词级分词带来的“压缩”效果实际上非常重要——它能让模型一次读取更长的文本序列。但是，如果你尝试为一个大型数据集（如今的数据集可能包含数万亿个单词）构建词级词表，那么这个词表将会大到难以处理，可能包含上亿个词条。而如果你为了限制词表大小而强行压缩它，那么会导致大量文本被编码成“[unk  未知字符]”，从而丢失宝贵的信息。

这些问题促使一种新的分词方式流行起来——子词分词（subword tokenization），它试图在词级和字符级分词之间找到一个平衡点。

#### ==子词分词==

子词分词（Subword tokenization）的目的是结合字符级编码和词级编码的优点。希望既能拥有词级分词器（Word Tokenizer）那种输出的简洁性，又能具备字符级分词器（CharTokenizer）那种用极小词表就能编码各种输入的能力。

可以把寻找理想分词器的过程，看作是在寻找一种理想的数据压缩方式。减少词元（token）的熟练，相当于压缩输入序列的总体长度；而使用更小的词表，则能减少表示每个词元所需的存储字节数。如果能同时做到这两点，就可以把短且信息密度高的序列输入到深度学习模型中。

压缩与分词之间的这种类比并非一开始就显而易见，但事实证明它非常有用。在过去十年的自然语言处理研究中，最实用，对有效的技巧之一是重新利用1990年代的一种无损压缩算法——字节对编码（Byte-Pair Encoding，BPE）来做分词。这一算法至今仍被CharGPT以及许多其他模型所采用。

字节对编码（BPE）的核心思想是：从最基础的字符级词表开始，逐步的将出现频率最高的字符对（pair）合并，形成越来越长的子词序列（找出在语料库中相邻出现最频繁的符号对（pair），逐步合并成更大的子词。）

将实现一个使用BPE算法的分词器

```python
data = [
    "the quick brown fox",
    "the slow brown fox",
    "the quick brown foxhound",
]  # 假设这是一个数据集
```

与WordTokenizer（词级分词器）类似，首先要统计文本中所有单词的出现次数。

在创建单词计数字典的过程中，会把所有文本拆成单个字符，

然后用空格将这些字符连接起来

这样处理的目的是：

在接下来的步骤中，就能更方便的统计并合并字符对（character pairs）。

```python
import collections
import regex as re
def count_and_split_words(data):
    counts = collections.Counter()  #创建了一个空的计数器
    for line in data:
        line = line.lower()
        for word in re.findall(r"[\w]+|[.,!?;]", line):
            chars = re.findall(r".", word)
            split_word = " ".join(chars)
            counts[split_word] += 1
    return dict(counts)

counts = count_and_split_words(data)
```

```python
counts
```

为了拆分后的词频率统计上应用 字节对编码（Btye-Pair Encoding，BPE），需要找到一堆字符并将他们合并成一个新的符号。

具体来说，会在所有单词中遍历所有可能的字符对（character pairs），然后合并其中出现频率最高的一对。

在前面的例子中，最常见的字符对是（“o”，“w”），它出现在单词“brown”（在数据中出现了三次）和“slow”（出现一次）中。因此将这对字符合并为一个新的符号“ow”，并把所有出现的“ow”替换成“ow”。

接着继续重复这个过程：统计新的字符对频率、找到最常见的一对并进行合并。不同的是，现在“ow”被视为一个整体的符号，它可能会在于“l”合并成“low”。

通过这种不断合并出现频率最高的符号对的方式，逐步归建初一个越来越大的子词词表（subword vocabulary）。

```python
def count_pairs(counts):
    pairs = collections.Counter()
    for word, freq in counts.items():
        symbols = word.split()
        for pair in zip(symbols[:-1], symbols[1:]):
            pairs[pair] += freq

    return pairs

def merge_pair(counts, first, second):
    #  在“空格分隔的词元序列”中，前后都不是字母/数字的地方，找出 完整独立的“{first} {second}” 组合。
    split = re.compile(f"(?<!\S){first} {second}(?!\S)")

    # 把所有的组合 换成 合并的
    merged = f"{first}{second}"
    return {split.sub(merged, word): count for word, count in counts.items()}

for i in range(10):
    pairs = count_pairs(counts)
    first, second = max(pairs, key=pairs.get)
    counts = merge_pair(counts, first, second)
    print(list(counts.keys()))
```

==可以看到，高频词通常会被完全合并成一个整体，而低频词则只会被部分合并==。

接下来，可以把这一过程扩展为一个完整的函数，用于构建 字节对编码（Byte-Pair Encoding, BPE）词表。

首先以输入文本中出现的所有字符作为初始词表，
然后不断地将出现频率最高的符号对（pair）合并，
逐步向词表中加入越来越长的子词（subword），
直到词表的大小达到设定的目标。

同时，还需要维护一个单独的合并规则字典（merge rules），
记录每次合并的符号对及其合并顺序（rank order）。

在下一步中，将利用这些合并规则来对新的输入文本进行分词。

```python
def compute_sub_word_vocabulary(dataset, vocab_size):
    counts = count_and_split_words(dataset)

    char_counts = collections.Counter()
    for word in counts:
        for char in word.split():
            char_counts[char] += counts[word]

    most_common = char_counts.most_common()
    vocab = ["[UNK]"] + [char for char, freq in most_common]
    merges = []

    while len(vocab) < vocab_size:
        pairs = count_pairs(counts)
        if not pairs:
            break
        first, second = max(pairs, key=pairs.get)
        counts = merge_pair(counts, first, second)
        vocab.append(f"{first}{second}")
        merges.append(f"{first} {second}")

    vocab = dict((token, index) for index, token in enumerate(vocab))
    merges = dict((token, rank) for rank, token in enumerate(merges))

    return vocab, merges
```

让来构建一个 SubWordTokenizer（子词分词器），它能够根据学到的 **合并规则（merge rules)** 来对新的输入文本进行分词。

其中，standardize() 和 index() 两个步骤可以与 WordTokenizer（词级分词器） 保持一致，所有的变化都将发生在 split() 方法 中。

在分词步骤中，首先将输入文本按空格切分成单词，然后再将每个单词拆分成字符，接着应用训练得到的合并规则，逐步将相邻字符合并。

经过这些合并后，剩下的就是子词（subwords） ——这些子词可能是完整的单词、单词的一部分，也可能只是单个字符，具体取决于该单词在训练数据中的出现频率。

最终，这些子词（subwords）就构成了的输出词元（tokens）。

```python
class SubWordTokenizer:
    def __init__(self, vocabulary, merges):
        self.vocabulary = vocabulary
        self.merges = merges
        self.unk_id = vocabulary["[UNK]"]

    def standardize(self, inputs):
        return inputs.lower()

    def bpe_merge(self, word):
        while True:
            # 匹配word里所有的符号对
            pairs = re.findall(r"(?<!\S)\S+ \S+(?!\S)", word, overlapped=True)
            if not pairs:
                break

            # 通过rank 执行merge规则，最频繁的 符号对最先合并
            best = min(pairs, key=lambda pair: self.merges.get(pair, 1e9))
            if best not in self.merges:
                break

            first, second = best.split()
            split = re.compile(f"(?<!\S){first} {second}(?!\S)")
            merged = f"{first}{second}"
            word = split.sub(merged, word)
        return word


    def split(self, inputs):
        tokens = []
        # 切分单词
        for word in re.findall(r"[\w]+|[.,!?;]", inputs):
            # 通过空格连接字母
            word = " ".join(re.findall(r".", word))

            # 应用BPE编码规则
            word = self.bpe_merge(word)
            tokens.extend(word.split())
        return tokens

    def index(self, tokens):
        return [self.vocabulary.get(t, self.unk_id) for t in tokens]

    def __call__(self, inputs):  #这个是被调用的时候触发
        inputs = self.standardize(inputs)
        tokens = self.split(inputs)
        indices = self.index(tokens)
        return indices
```

```python
vocabulary, merges = compute_sub_word_vocabulary(moby_dick, 2_000)
sub_word_tokenizer = SubWordTokenizer(vocabulary, merges)
```

```python
print("Vocabulary length:", len(vocabulary))
print("Vocabulary start:", list(vocabulary.keys())[:10])
print("Vocabulary end:", list(vocabulary.keys())[-7:])
print("Line length:", len(sub_word_tokenizer("Call me Ishmael. Some years ago--never mind how long precisely."
)))
```

对于的测试句子来说，SubWordTokenizer（子词分词器） 的分词结果稍微比 WordTokenizer（词级分词器） 长一些（16 个词元 vs 13 个词元），
但与 WordTokenizer 不同的是，SubWordTokenizer 能够对《白鲸记》（Moby Dick）中的每一个单词进行分词，而无需使用 "[UNK]"（未知词）标记。SubWordTokenizer 不需要 [UNK]，因为它的词表覆盖了所有字符（字符级基础），任何新词都能被拆分成已知的子词或字符组合。

==因为词表中包含了源文本中的所有字符，所以在最糟糕的情况下，模型也只是把一个单词拆成单个字符来处理。换句话说，在保持较短平均词元长度的同时，又能用一个较小的词表有效地处理罕见词。 这正是 **子词分词器（subword tokenizer**的优势所在==。

你可能会注意到，运行这段代码的速度要明显慢于字符级或词级分词器——大约需要一分钟左右。这是因为学习合并规则（merge rules）的过程远比简单地统计输入数据集中的单词频率复杂得多。虽然这是子词分词的一项缺点，但在实际应用中，这通常并不是什么严重问题：一个模型只需要学习一次词表，
而子词词表学习的开销，相比于模型训练成本，几乎可以忽略不计。

已经看到了三种不同的文本分词方法。现在，已经能够把文本转换为数值输入，接下来就可以进入模型训练阶段了。

虽然理解分词器的工作原理非常重要，但在实际项目中，几乎不需要自己从零实现一个分词器。Keras（以及大多数深度学习框架）都提供了现成的文本分词工具。

**应该使用哪种分词技术？**

在处理一个新的文本建模问题时，首先需要回答的问题之一就是：

> **该如何对输入文本进行分词（tokenization）？**

如果使用的是**预训练模型（pretrained model）**，这个问题其实是**没有选择的**：
你必须严格遵循模型在预训练阶段所使用的**完全相同的分词方式**，
否则就会破坏模型权重中对输入词元所学习到的有用表示。



如果是**从零开始训练模型**，则可以根据任务的特点灵活选择分词方式。
一般来说，**词级（word-level）** 或 **子词级（subword-level）** 分词所带来的“压缩效果”极其重要，不可忽视。
输入序列平均长度越短，模型就越容易捕捉文本中的**长距离依赖关系（long-range dependencies）**，
从而提升整体性能。
这正是为什么 **子词分词（subword tokenization）** 成为现代语言模型的主流选择：
它既能处理罕见词或拼写错误的单词，
又不会让常见词的 token 数量暴涨。



不过，**没有一种分词方式是万能的**。
在某些 NLP 任务中（例如**拼写纠错**），
使用**字符级分词（character-level tokenization）** 可能更有优势，
因为它能捕捉到更底层的细节。

相反，**词级分词（word-level tokenization）** 的优势在于简单直观：
每个模型输入都对应一个人类可读的单词。
这不仅易于理解，还使得分析“哪些 token 对预测结果最重要”更加直观明了。

### 文本分类

```python
import keras
import os, pathlib, shutil, random

zip_path = keras.utils.get_file(
    origin="https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz",
    fname="imdb",
    extract=True,
)
```

```python
imdb_extract_dir = pathlib.Path(zip_path) / ".." / "aclImdb"
print(imdb_extract_dir)
```

```python
print(open(imdb_extract_dir / "train" / "pos" / "4077_10.txt", "r").read())
```

```
for path in imdb_extract_dir.glob("*/*"):
    if path.is_dir():
        print(path)
```

```python
# Splits the training data into a train set and a validation set
train_dir = pathlib.Path("imdb_train")
test_dir = pathlib.Path("imdb_test")
val_dir = pathlib.Path("imdb_val")

# Moves the test data unaltered
shutil.copytree(imdb_extract_dir / "test", test_dir)

# train valid split
val_percentage = 0.2
for category in ("neg", "pos"):
    src_dir = imdb_extract_dir / "train" / category
    src_files = os.listdir(src_dir)
    random.Random(1337).shuffle(src_files)
    num_val_samples = int(len(src_files) * val_percentage)

    os.makedirs(val_dir / category)
    for file in src_files[:num_val_samples]:
        shutil.copy(src_dir / file, val_dir / category / file)
    os.makedirs(train_dir / category)
    for file in src_files[num_val_samples:]:
        shutil.copy(src_dir / file, train_dir / category / file)
```

```python
from keras.utils import text_dataset_from_directory

batch_size = 32
train_ds = text_dataset_from_directory(train_dir, batch_size=batch_size)
val_ds = text_dataset_from_directory(val_dir, batch_size=batch_size)
test_ds = text_dataset_from_directory(test_dir, batch_size=batch_size)
```

#### bag of words（词袋模型）

Bag of Words（词袋模型）” 是自然语言处理（NLP）中一种简单且常用的文本表示方法，核心思想是将文本视为一个 “装着单词的袋子”，只关注文本中单词的出现频率，而忽略单词的顺序、语法和句法结构。

核心特点：
忽略顺序：==文本中的单词顺序不影响最终表示（例如，“猫抓老鼠” 和 “老鼠抓猫” 在词袋模型中会被视为相似的文本）==。
关注频率：==只统计每个单词在文本中出现的次数==。

工作流程：
构建词汇表（Vocabulary）：从所有训练文本中提取所有不重复的单词，形成一个固定的词汇表（例如 ["猫", "老鼠", "抓", "吃"]）。
文本向量化：对于任意一段文本，用一个向量表示它，向量的长度等于词汇表的大小，每个位置的值对应词汇表中该单词在文本中的出现次数。

举例：
词汇表：["猫", "老鼠", "抓", "吃"]
文本 1：“猫抓老鼠，猫吃老鼠”
向量：[2, 2, 1, 1]（“猫” 出现 2 次，“老鼠” 出现 2 次，“抓” 1 次，“吃” 1 次）
文本 2：“老鼠抓猫”
向量：[1, 1, 1, 0]

优缺点：
优点：简单易实现，计算效率高，能在一定程度上反映文本的主题（例如 “猫”“老鼠” 出现频繁的文本可能与动物相关）。
缺点：丢失了单词的顺序和语义关系（例如 “我喜欢你” 和 “你喜欢我” 向量相同，但语义可能不同）；无法处理一词多义或多词一义的问题；词汇表可能非常大，导致向量稀疏（大部分位置为 0）。

应用场景：
常用于文本分类、情感分析等基础 NLP 任务的入门级方法，也常作为更复杂模型（如 TF-IDF）的基础。例如，用词袋模型表示电影评论文本，再结合分类算法判断评论是正面还是负面。
简单说，词袋模型是一种 “化繁为简” 的文本表示法，通过单词频率捕捉文本特征，虽有局限性，但仍是 NLP 中理解文本表示的基础概念。

```python
from keras import layers

max_tokens = 20_000

text_vectorization = layers.TextVectorization(
    max_tokens=max_tokens, #词表最大容量
    split='whitespace',  #按照空格分词
    output_mode='multi_hot',  #多热编码
)

train_ds_no_labels = train_ds.map(lambda x,y: x)
text_vectorization.adapt(train_ds_no_labels)

bag_of_words_train_ds = train_ds.map(
    lambda x, y: (text_vectorization(x), y)
)
bag_of_words_val_ds = val_ds.map(
    lambda x, y: (text_vectorization(x), y)
)
bag_of_words_test_ds = test_ds.map(
    lambda x, y: (text_vectorization(x), y)
)
```

```python
x, y = next(bag_of_words_train_ds.as_numpy_iterator())
x.shape
y.shape
```

```python
def build_linear_classifier(max_tokens, name):
    inputs = keras.Input(shape=(max_tokens,))
    outputs = layers.Dense(1, activation="sigmoid")(inputs)
    model = keras.Model(inputs, outputs, name=name)
    model.compile(
        optimizer="adam",
        loss="binary_crossentropy",
        metrics=["accuracy"],
    )
    return model

model = build_linear_classifier(max_tokens, "bag_of_words_classifier")
```

```python
model.summary()
```

```python
early_stopping = keras.callbacks.EarlyStopping(
    monitor="val_loss",
    restore_best_weights=True,
    patience=2,
)
history = model.fit(
    bag_of_words_train_ds,
    validation_data=bag_of_words_val_ds,
    epochs=10,
    callbacks=[early_stopping],
)
```

```python
import matplotlib.pyplot as plt

accuracy = history.history["accuracy"]
val_accuracy = history.history["val_accuracy"]
epochs = range(1, len(accuracy) + 1)

plt.plot(epochs, accuracy, "r--", label="Training accuracy")
plt.plot(epochs, val_accuracy, "b", label="Validation accuracy")
plt.title("Training and validation accuracy")
plt.legend()
plt.show()
```

```python
test_loss, test_acc = model.evaluate(bag_of_words_test_ds)
test_acc
```

#### Bigram Model（二元元模型）

Bigram Model（二元元模型） 是自然语言处理（NLP）中一种基础的统计语言模型，==核心思想是通过相邻两个单词（或字符）的共现概率来预测文本序列==

```python
max_tokens = 30_000
text_vectorization = layers.TextVectorization(
    max_tokens=max_tokens,
    # Learns a word-level vocabulary
    split="whitespace",
    output_mode="multi_hot",
    # Considers all unigrams and bigrams
    ngrams=2,
)
text_vectorization.adapt(train_ds_no_labels)
```

```python
text_vectorization.get_vocabulary()
```

```python
bigram_train_ds = train_ds.map(lambda x, y: (text_vectorization(x), y))
bigram_val_ds = val_ds.map(lambda x, y: (text_vectorization(x), y))
bigram_test_ds = test_ds.map(lambda x, y: (text_vectorization(x), y))
```

```python
x, y = next(bigram_train_ds.as_numpy_iterator())
x.shape
```

```python
model = build_linear_classifier(max_tokens, "bigram_classifier")
model.fit(
    bigram_train_ds,
    validation_data=bigram_val_ds,
    epochs=10,
    callbacks=[early_stopping],
)
```

```python
test_loss, test_acc = model.evaluate(bigram_test_ds)
test_acc
```

### 序列模型

```python
max_length = 600
max_tokens = 30_000
text_vectorization = layers.TextVectorization(
    max_tokens =max_tokens,
    split="whitespace",
    output_mode="int",

    # pads / truncates to 600 tokens
    output_sequence_length=max_length,
)

text_vectorization.adapt(train_ds_no_labels)

sequence_train_ds = train_ds.map(
    lambda x, y: (text_vectorization(x), y)
)
sequence_val_ds = val_ds.map(
    lambda x, y: (text_vectorization(x), y)
)
sequence_test_ds = test_ds.map(
    lambda x, y: (text_vectorization(x), y)
)
```

```python
x, y = next(sequence_test_ds.as_numpy_iterator())
x.shape
x
```

#### 训练循环网络（双向RNN）

在每个时间步，常规循环层在生成输出之前只查看过去和现在的输入，这意味这无法看到未来。为了依据未来的输入去决定现在的编码，一种解决方案是在相同的输入上运行两个循环层（一个从左到右读取单词，另一个从右到左读取他们），然后在每个时间步组合他们的输出（直接连接起来，直接参与该时间步的预测·）

![双向RNN](./images/RNN/p8.png)

```python
from keras import backend as K
from keras.layers import Layer

class OneHotEncoding(Layer):
    def __init__(self, depth, **kwargs):
        super().__init__(**kwargs)
        self.depth = depth

    def call(self, inputs):
       return K.one_hot(K.cast(inputs, "int32"), self.depth)

one_hot_encoding = OneHotEncoding(max_tokens)
```

```python
x, y = next(sequence_train_ds.as_numpy_iterator())
one_hot_encoding(x).shape
```

```python
hidden_dim = 64
inputs = keras.Input(shape=(max_length,), dtype="int32")
x= one_hot_encoding(inputs)
x = layers.Bidirectional(layers.LSTM(hidden_dim))(x)
x = layers.Dropout(0.5)(x)

outputs = layers.Dense(1, activation="sigmoid")(x)
model = keras.Model(inputs, outputs, name="lstm_with_one_hot")
model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"],
)
```

```python
model.summary()
```

```python
# WARNING: 训练时间非常长
model.fit(
    sequence_train_ds,
    validation_data=sequence_val_ds,
    epochs=10,
    callbacks=[early_stopping],
)
```

```python
test_loss, test_acc = model.evaluate(sequence_test_ds)
test_acc
```

It’s common to see word embeddings that are 256-dimensional, 512-dimensional, or 1,024-dimensional when dealing with very large vocabularies. On the other hand, one-hot encoding words generally leads to vectors that are 30,000-dimensional in the case of our current vocabulary. So word embeddings pack more information into far fewer dimensions.

![token到embedding](./images/RNN/p9.png)

The Embedding layer takes as input a rank-2 tensor with shape (batch_size, sequence_length), where each entry is a sequence of integers. The layer returns a floating-point tensor of shape (batch_size, sequence_length, embedding_size).

```python
hidden_dim = 64

inputs = keras.Input(shape=(max_length,), dtype="int32")

x = keras.layers.Embedding(
    input_dim=max_tokens,
    output_dim=hidden_dim,
    mask_zero=True, # mask all elements that initially conatained a zero
)(inputs)
x = keras.layers.Bidirectional(keras.layers.LSTM(hidden_dim))(x)
x = keras.layers.Dropout(0.5)(x)
outputs = keras.layers.Dense(1, activation="sigmoid")(x)
model = keras.Model(inputs, outputs, name="lstm_with_embedding")
model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"],
)
```

```python
model.fit(
    sequence_train_ds,
    validation_data=sequence_val_ds,
    epochs=10,
    callbacks=[early_stopping],
)
```

```python
test_loss, test_acc = model.evaluate(sequence_test_ds)
test_acc
```

#### 预训练词嵌入

```python
imdb_vocabulary = text_vectorization.get_vocabulary()
tokenize_no_padding = keras.layers.TextVectorization(
    vocabulary=imdb_vocabulary,
    split="whitespace",
    output_mode="int"
)
```

```python
import tensorflow as tf

# Words to the left or right of label
context_size = 4
# Total window size
window_size = 9

def window_data(token_ids):
    num_windows = tf.maximum(tf.size(token_ids) - context_size * 2, 0)
    windows = tf.range(window_size)[None, :]
    windows = windows + tf.range(num_windows)[:, None]
    windowed_tokens = tf.gather(token_ids, windows)
    return tf.data.Dataset.from_tensor_slices(windowed_tokens)

def split_label(window):
    left = window[:context_size]
    right = window[context_size + 1 :]
    bag = tf.concat((left, right), axis=0)
    label = window[context_size]
    return bag, label

# Uses all training data, including the unsup/ directory
dataset = keras.utils.text_dataset_from_directory(
    imdb_extract_dir / "train", batch_size=None
)
# Drops label
dataset = dataset.map(lambda x, y: x, num_parallel_calls=8)
# Tokenizes
dataset = dataset.map(tokenize_no_padding, num_parallel_calls=8)
# Creates context windows
dataset = dataset.interleave(window_data, cycle_length=8, num_parallel_calls=8)
# Splits middle wonder into a label
dataset = dataset.map(split_label, num_parallel_calls=8)
```

```python
hidden_dim = 64
inputs = keras.Input(shape=(2 * context_size,))
cbow_embedding = layers.Embedding(
    max_tokens,
    hidden_dim,
)
x = cbow_embedding(inputs)
x = layers.GlobalAveragePooling1D()(x)
outputs = layers.Dense(max_tokens, activation="sigmoid")(x)
cbow_model = keras.Model(inputs, outputs)
cbow_model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["sparse_categorical_accuracy"],
)
```

```python
cbow_model.summary()
```

```python
dataset = dataset.batch(1024).cache()
cbow_model.fit(dataset, epochs=4)
```

```python
inputs = keras.Input(shape=(max_length,))
lstm_embedding = layers.Embedding(
    input_dim=max_tokens,
    output_dim=hidden_dim,
    mask_zero=True,
)
x = lstm_embedding(inputs)
x = layers.Bidirectional(layers.LSTM(hidden_dim))(x)
x = layers.Dropout(0.5)(x)
outputs = layers.Dense(1, activation="sigmoid")(x)
model = keras.Model(inputs, outputs, name="lstm_with_cbow")

lstm_embedding.embeddings.assign(cbow_embedding.embeddings)

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"],
)
model.fit(
    sequence_train_ds,
    validation_data=sequence_val_ds,
    epochs=10,
    callbacks=[early_stopping],
)
```

## 图像语义分割

<img alt="语义分割图片" height="120" src="./images/segmentation/p1.png" width="600"/>

将图像每个像素分类。 todo: 其他分割类型，以及和语义分割的区别

<img alt="语义分割输出" height="500" src="./images/segmentation/p3.png" width="600"/>

应用场景：医学影像，视频会议软件里的背景模糊

![语义分割应用场景](./images/segmentation/p2.png)

这个任务的困难点：当图像通过常规CNN时，它们会逐渐失去空间分辨率（由于步幅大于1的层），因此，常规CNN可能最终知道图像左下角某处有一个人，但不会比这个更精确。

### 转置卷积（Transpose Convolution）

问题：如何在神经网络中让特征图变大？

需要上采样操作，用转置卷积（上采样）可以实现 out=(in−1)⋅stride−2⋅padding+kernel_size

为什么转置卷积：里面有可学习参数，不是人为预定义好的上采样操作

输出的计算方式：对每一个输入元素，拿着卷积核“铺一块”值出去（输入值 * 卷积核），重叠部分累加，stride决定铺块的步长； 所以stride越大，输出的形状越大；padding决定从输出中去掉多少

简单演示下计算过程：https://github.com/vdumoulin/conv_arithmetic/blob/master/README.md

```python
import torch
```

```python
conv_trans = torch.nn.ConvTranspose2d(1, 1, kernel_size=3, padding=1, stride=2)

#输出高度 = (输入高度 - 1) × stride + kernel_size - 2×padding
#输出宽度 = (输入宽度 - 1) × stride + kernel_size - 2×padding
```

```python
conv_trans.weight.data = torch.tensor([[1,2,1],
                                       [2,0,1],
                                       [0,2,1]], dtype=torch.float).resize(1,1,3,3)  # B C H W
conv_trans.bias.data = torch.tensor([0.])
```

```python
conv_trans(torch.tensor([[2,1],
                         [3,2]], dtype=torch.float).resize(1,1,2,2))
```

```python
conv_ = torch.nn.Conv2d(1, 1, 3, stride=1, padding=0, bias=False)
```

```python
# 反转卷积 和 正向卷积的联系: 首先插入空的行和列来拉伸图像，然后执行常规的卷积
# 注意是 常规的卷积
conv_.weight.data = torch.tensor([[1,2,0],
                                  [1,0,2],
                                  [1,2,1]], dtype=torch.float).resize(1,1,3,3)

conv_(torch.tensor([[0, 0, 0, 0, 0],
                    [0, 2, 0, 1, 0],
                    [0, 0, 0, 0, 0],
                    [0, 3, 0, 2, 0],
                    [0, 0, 0, 0, 0]], dtype=torch.float).resize(1,1,5,5))
```

### U-Net架构

语义分割最好的框架中使用了跳过连接来从更低的层恢复更精细的细节：CNN输出经过几次上采样后，添加更低层的输出

U-Net除了对图像使用了先缩小在放大的卷积外，还使用了一种跳连（不是ResNet中残差连接的跳连，而是把两份输出拼接在一起）。这样，在反卷积层中，不仅有来自上一层的输入，还有来自前面大小相同的正卷积的结果。这样做的好处是，后半部分的网络既能获得前一个卷积的抽象，高级的输入，又能获得前半部分网络中具体，低级的特征（比如形状）

长方形的width想成是通道数量，长方形的height想象成特征图的尺寸。U-Net的前半部分和常见的CNN一样，缩小图像大小，增大图像通道数。而在后半部分中，每次上采样时，一般的通道来自上一层的输出，另一半的通道来自与网络前半部分。U-Net结构图是一个“U”,因此叫做U-Net

<img alt="U-Net架构" height="800" src="./images/segmentation/p4.png" width="800"/>

特点：转置卷积上采样，编码器（encoder）和解码器（decoder）结构

- 编码器部分
1. 目的：提取语义特征
2. 结构组成：每个阶段包含两个卷积 + ReLU, 一次pooling；特征图尺寸越来越小，通道数逐步增加
3. 输入图像 -> 多级特征提取（主干网络） -> 最底部压缩表示

- 解码器部分
1. 目的：==还原空间分辨率，实现像素级分类==
2. 结构组成：==每个阶段包含一次转置卷积实现上采样，跳跃连接将编码层的特征图拼接过来; 卷积+ReLU==
3. 从下往上，逐层恢复空间分辨率，最终输出和原图大小一致。

跳过连接的作用：保留上下文，防止过拟合（不经过隐藏层的特征也要参与最后的预测）

### 数据集

CamVid 驾驶场景数据集，收集了701张驾驶场景语义分割图像，划分为训练、验证和测试，分别有367，101和 233 个样本。

### 代码

1. CamVid 数据集读取
2. 模型搭建
3. 功能函数：iou计算
4. 整体代码框架



- 数据集读取

注意标签是如何存储的，图像分割需要的标签是什么，如何转

Dataset实现抓住__getitem__要返回 image tensor和 label的本质，顺着这个目的理解代码设计

- 模型搭建

模型：
unet: https://github.com/yassouali/pytorch-segmentation/blob/master/models/unet.py

backbone下载：
https://github.com/yassouali/pytorch-segmentation/blob/master/models/resnet.py

backbone是什么？ 把输入图片转换成多尺度、语义更丰富的特征图（feature maps）。常用的 backbone都是分类网络改出来的，这些网络本来是做图像分类的，现在被用来当作“图像特征提取器”。backbone 不负责预测分割，只负责提特征。



- 功能函数：iou计算

图像分割指标评价
1. Accuracy: 逐像素分类计算准确率  #每个像素分类
2. mIOU（mean intersection over union, 均交并比）：广泛应用于语义分割中，mIOU指对每个类的IOU取平均得到

每个类的IOU = (target 交 prediction) / (target 并 prediction), 分子：分类正确的数量，分母：标签数量 + 预测的数量

![图像分割的混淆矩阵](./images/segmentation/p5.png)


实现
1. 输入是多个 真实值 和预测值，每对真实值和预测值都可以看成二维数组，数组里的值表示像素的分类
2. 计算混淆矩阵的伪代码：
    ```
    for each pixel:
        confusion[真实][预测]++
    ```
3. 难懂，但非常精妙+高效的更新逻辑
    ```
    mask = gt_label >= 0
    confusion += np.bincount(
        n_class * gt_label[mask].astype(int) + pred_label[mask],
        minlength=n_class ** 2)\
        .reshape((n_class, n_class))
    ```

4. 有了累积好的混淆矩阵后，计算IOU可以直接： 对角线的数 / (行和 + 列和 - 对角线的数)



- 整体代码框架

和图片分类项目非常类似

- 环境

conda env export --from-history

![环境安装](./images/segmentation/p6.png)

- 随堂练习：
1. 图像分割模型的可预测类别由哪个参数决定？（比如，分类模型是由最后一个FC层的神经元数量决定)
2. 单步调试，或者自己通过代码分析U-Net模型前向传播中的数据变换，完成下列表格：

```
| 步骤 | 类属性           | 具体网络层             | 数据输入形状       | 数据输出形状       |
|------|---------------- |------------------------|--------------------|--------------------|
| 1    | Self.start_conv  | Conv + BN + ReLU × 2  | [2, 3, 360, 480]   | [2, 64, 360, 480]  |
| 2    | Self.down1       |    x2conv + Max        |  [2,64,360,480]   |   [2,128,360,480]   |
| …    | Self.down2       |     x                   |                    |                    |

```

## 其他分割架构

写在前面，大模型时代下这些网络（图像分割，YOLO）还有什么用？

1.先进模型的底层架构也在借鉴以前的网络，不如残差连接，encoder-decoder模式，注意力，下采样+上采样，理解这些经典，经过实践验证的网络后，有助于理解其他网络架构

2.大模型无法替代对具体任务的理解，传统网络任然是工业主力：在真实工业环境中，城市摄像头、智慧交通、安防、医疗图像分割，OCR、条码识别、装配线检测绝大多数仍然在使用YOLO，U-Net/DeepLab/Sengnet，MobileNet/EfficientNet，因为他们小，块，省显存，能跑在边缘段（摄像头，嵌入式设备，手机），部署成本低，好维护，未来的工作，工程项目，高概率还是基于这些经典网络，而不是GPT-4 Vision 那种巨型模型。

### Segnet

![Segnet网络](./images/segmentation/p7.png)

SegNet = VGG 的卷积 + 最大池化（保存池化位置） → 再用池化索引把图还原回去 → 最后卷积输出分类结果。

1. Encoder 和 VGG 一模一样：Conv + Relu + MaxPool
2. Decoder 用 MaxPool 的 index 来“反池化”——按原来的位置还原

反池化：MaxPool2d(return_indices=True)，return_indices=True 表示池化时把“最大值的位置”也保存下来，反池化要把这个尺寸放大回去（unpool），必须知道 “哪些位置原来是最大值”。

反池化也是一种上采样。

上采样策略：
1. 反池化
2. 转置卷积
3. 最近邻插值（参考最近的像素），双线性插值（参考周围4个像素）

```python
# Encoder按这种方式实现
# self.encoder = nn.Sequential(
#     nn.Conv2d(in_ch, 64, 3, padding=1),
#     nn.ReLU(inplace=True),
#     nn.Conv2d(64, 64, 3, padding=1),
#     nn.ReLU(inplace=True),
#     nn.MaxPool2d(2, stride=2, return_indices=True)
# )

import torch.nn as nn
import torch

pool = nn.MaxPool2d(2, stride=2, return_indices=True)
unpool = nn.MaxUnpool2d(2, stride=2)
```

```python
x = torch.tensor([[[[ 1.,  2,  3,  4],
                    [ 5,  6,  7,  8],
                    [ 9, 10, 11, 12],
                    [13, 14, 15, 16]]]])
output, indices = pool(x)
```

```python
output, indices
```

```python
unpool(output, indices)

# decoder按这种方式实现：MaxUnpool2d起到上采样的作用
# self.decoder = nn.Sequential(
#     nn.MaxUnpool2d(2, stride=2),
#     nn.Conv2d(64, 64, 3, padding=1),
#     nn.ReLU(inplace=True),
#     nn.Conv2d(64, n_classes, 3, padding=1)
# )
```

### 初始学习率探索

论文 《Cyclical Learning Rates for Training Neural Networks》 提出一种寻找最优学习率的方法，可适用于各类神经网络的初始学习率设置。

1. 每个Iteration逐渐增加学习率，观察loss的变化
2. 选择一个损失下降最快的点对应的LR

![iteration vs loss](./images/segmentation/p8.png) ![iteration vs loss 2](./images/segmentation/p9.png)

工具： LR Finder，可实现论文中提及的学习率寻找策略: https://github.com/davidtvs/pytorch-lr-finder

下图为SegNet在CamVid上的区间测试结果，LR Finder会自动计算最优学习率为steepest gradient（陡峭的梯度）对应的LR为Suggested LR：8.30E-02

![最优学习率](./images/segmentation/p10.png)

### 梯度裁剪

训练segresnet-50过程中有时候会出现loss激增的的现象，通常是因为出现梯度过大导致的不稳定，可通过梯度裁剪来稳定模型训练

![梯度激增](./images/segmentation/p12.png)  ![梯度激增2](./images/segmentation/p13.png)

#### PyTorch提供了两个梯度裁剪函数

- clip_grad_norm_: Clips gradient norm of an iterable of parameters
- clip_grad_value_: Clips gradient of an iterable of parameters at specified value

==clip_grad_norm_ 限制「梯度的整体范数（长度）」，clip_grad_value_ 限制「每个梯度元素的具体数值大小」==

==为什么要梯度裁==剪

训练时，模型参数的梯度可能因为链式求导累积而变得极大（比如 RNN、Transformer 等序列模型容易出现）。过大的梯度会导致参数更新步长失控（比如权重直接变成 NaN/Inf），模型无法收敛。梯度裁剪就是通过「强制限制梯度的 “大小”」，让训练更稳定

两者都是解决「梯度爆炸」的工具，核心是 “限制梯度大小”；
clip_grad_norm_ 是「全局比例裁剪」，保留梯度方向和相对大小，更推荐日常使用；
clip_grad_value_ 是「局部硬截断」，实现简单但可能破坏梯度方向，适合梯度异常波动的场景；
==使用时机：反向传播（loss.backward()）之后、优化器更新（optimizer.step()）之前（必须先有梯度，再裁剪）==

==clip_grad_norm关键参数==
参数	作用
parameters	要裁剪梯度的参数集合（比如 model.parameters()）
max_norm	梯度范数的上限（比如 1.0、5.0，超参需调）
norm_type	范数类型（默认 2 → L2 范数，即欧几里得范数；1 → L1 范数，即绝对值和）

==clip_grad_value_关键参数==
参数	作用
parameters	要裁剪梯度的参数集合（同 clip_grad_norm_）
clip_value	梯度的截断阈值（比如 0.5、1.0，超参需调），必须是正数

==三、核心区别对比（表格更清晰）==
维度	clip_grad_norm_	clip_grad_value_
作用对象	所有参数梯度的「整体范数」	单个参数的「每个梯度元素」
裁剪逻辑	比例缩放（保持梯度方向，缩小整体长度）	硬截断（直接限制单个值的上下限）
超参选择	需要指定 max_norm（范数上限）和 norm_type（范数类型）	只需要指定 clip_value（数值阈值）
梯度方向影响	不改变方向（仅缩放长度）	可能改变局部方向（比如大梯度被硬截断）
适用场景	更常用（尤其序列模型、Transformer），能保留梯度相对关系

思路：统计模型训练过程中的梯度的直方图，设定clip的阈值

![梯度直方图](./images/segmentation/p11.png)

### 代码

1. SegNet模型搭建
2. LR range test
3. 梯度裁剪
4. 推理

### 其他模型及模型对比

- DeeplabV3+

![DeeplabV3+架构](./images/segmentation/p14.png)

1. 主干网络：提取浅层特征
2. 空洞卷积ASPP模块
3. 浅层特征 + 上采样的Decoder

空洞卷积：将任何卷积层的dilation_rate超参数设置为2或更大的值会创建一个空洞卷积层。这等效于使用带有通过插入零行和零列进行扩张的过滤器和常规卷积层。例如[[1,2,3]]的1 * 3 过滤器可能会以4的扩张率进行扩张，导致扩张后的滤波器为[[1,0,0,0,2,0,0,0,3]]。这使得卷积层在没有计算代价和不使用额外参数的情况下具有更大的感受野。

![ASPP模块](./images/segmentation/p15.png)

ASPP = Atrous Spatial Pyramid Pooling
它包含下面 5 个并行分支：

1×1 卷积（不带空洞）

3×3 卷积 dilation=6

3×3 卷积 dilation=12

3×3 卷积 dilation=18

全局平均池化（Global Average Pooling）

空洞卷积扩大感受野，全局平均池化看全图，提供全局语义线索



#### 一. 为什么要这么多模型？为什么深度学习里模型不统一？

1. 没有万能模型，只有适合不同场景的模型

* SegNet：快、轻、简单，但精度一般
* UNet：结构对称、细节好、泛化强
* DeepLabv3+：多尺度、全局语义强，精度最好

不同的应用场景，比如：

* 医疗
* 工业检测
* 城市道路
* 移动设备
* 实时监控

**需求差异太大，不可能一个模型统一所有场景。**


2. 工程永远是速度、精度、资源的妥协

模型选择阶段都在回答一个问题：
要精度还是要速度？ 要细节还是要全局？ 要轻还是要强？

不同模型就是在这些权衡中做出不同选择。


3. 数据不同 → 合适的模型不同

* 小数据：UNet 这种带 skip connection 的效果好
* 大数据：DeepLabv3+ 这种大感受野、多尺度的优势明显
* 嵌入式设备：SegNet 或 MobileNet 版本更好

**数据规模、数据难度决定了模型的上限。**



4. 工程选型非常重要，不懂多模型导致项目受限

实际部署项目时，你要能判断：

* 在当前硬件下运行速度够不够快 有没有实时性要求？ （运行速度）
* 模型是否要部署到边缘设备 存储空间够不够 ？ （存储）
* 训练的数据量大吗？
* 精度的要求是什么？

这些都决定应该用哪个模型。

**开发项目不是会“一个模型 跑起来就行”，而是会“选模型”。**

#### 二. SegNet / UNet / DeepLabv3+ 对比

SegNet：最轻量、速度最快的 encoder–decoder

| 特点     | 说明                                  |
| -------- | ------------------------------------- |
| 结构简单 | VGG encoder + MaxUnpool decoder       |
| 核心机制 | MaxPool + Pooling Indices → MaxUnpool |
| 优点     | 快、占显存少、易部署                  |
| 缺点     | 精度一般，全局语义弱                  |
| 适用场景 | 嵌入式设备 / 低算力工控板             |

**SegNet是小设备要跑深度学习做图像分割的选择**

UNet：细节最强、泛用性最好

| 特点     | 说明                                    |
| -------- | --------------------------------------- |
| 结构     | 标准 Encoder–Decoder + Skip connections |
| 核心机制 | 下采样语义 → 上采样细节 + 跳连接融合    |
| 优点     | 边缘清晰、细节好、小数据也能训          |
| 缺点     | 缺乏全局信息，大场景表达一般            |
| 应用场景 | 医疗图像、显微镜                        |


**UNet 是“对边缘和细节要求高”的项目首选**


DeepLabv3+：多尺度能力最强、精度最佳

| 特点     | 说明                                       |
| -------- | ------------------------------------------ |
| 结构     | Backbone + ASPP + Decoder                  |
| 核心机制 | 空洞卷积 + 多尺度特征融合（ASPP）          |
| 优点     | 大目标、小目标都能处理，全局语义最强       |
| 缺点     | 大、慢、算力要求高                         |
| 应用场景 | 道路分割、街景分割、复杂工业场景、自动驾驶 |


**DeepLabv3+ 适用精度优先，大场景**

预算有限 → SegNet

小数据集训、边缘清晰 → UNet

高精度、多尺度能力 → DeepLabv3+

## 人像分割

1. 网页端提供人像分割
2. 实时分割模型--BiseNet
3. 人像分割数据集Portrait Matting
4. Coding

### 网页短提供人像分割

算法工程师需要从存储和速度角度考虑模型的选择，速度受图片分辨率，运算设备和模型设计三方面影响

![人像分割拓扑结构](./images/segmentation/p16.png)

算法工程师核心：找一个速度快，精度高，存储空间少的模型能完成这个任务，模型选择

### BiSeNet

BiSeNet由旷世提出的一种实时语义分割模型，在Titan XP，2048*1024分辨率可达到105FPS

实时的定义：大于30FPS(每秒帧率)，FPS即每秒处理图片数量

速度与硬件息息相关，不能抛开硬件谈速度

处理图片需要包括下列步骤，光关注模型预测的帧率不够

1. 输入阶段 (Input)

   * 用户提供图像文件（如 JPG/PNG）

2. 图像解码与预处理 (Decoder)

   * 将图像文件从压缩格式解码为像素矩阵
   * 调整尺寸、归一化等
   * 转换为张量（Tensor）

3. 送入模型 (Img → M)

   * 预处理后的图像张量输入模型
   * 经过 backbone、特征提取、解码头等模块
   * 输出 logits 或特征图

4. 输出处理 (Out)

   * 计算 argmax 得到最终分类/分割结果
   * 映射到类别颜色图（Segmentation）或标签（Classification）
   * 返回展示结果

==BiSeNet分析了模型结构层面的加速的方法，并提出双分支的BiSeNet来加速==

(a)在输入和模型上改动
1. 原始图像resize，缺点：丢失空间信息
2. 删减网络层，以提速。缺点：模型容量下降，精度降低

(b) U型弥补丢失的空间信息

缺点：慢

<img alt="双分支结构" height="600" src="./images/segmentation/p17.png" width="600"/>

BiSeNet主要有两大分支构成，分别是Spatial分支和Context分支, Spatial分支采用小步长的策略，少降低分辨率，以保留更多空间信息

Context分支采用快速下降分辨率的策略，使特征具有丰富的感受野

最后利用特征融合模块FFM，将两个分支特征进行融合即可输出

<img alt="双分支结构2" height="400" src="./images/segmentation/p18.png" width="600"/>

思考：ARM的作用是？

![ARM模块](./images/segmentation/p19.png)

ARM: Attention Refinement Module 注意力机制模块
FFM: Feature Fusion Module, 特征融合模块，设计一个能将特征图融合在一起的模块

<img alt="FFM模块" height="600" src="./images/segmentation/p20.png" width="400"/>

FFM结构像缝合怪：拼接+卷积，注意力，残差连接一起用

辅助损失：在Context分支输出的特征图直接用于计算分割结果，Feature map输入到一个conv层用于输出分割结果

辅助损失的作用：
1. 中间的特征图也能学习和目标相关的东西，而不依赖于网络的其余部分
2. 梯度的有效反向传播

BiSeNet 的最终 Loss = 主损失 + 0.4 ×(两个辅助分支的损失之和)

![BiSeNet损失](./images/segmentation/p21.png)

### 人像分割数据集

Portrait Dataset 2000

Portrait 数据集由香港中文大学于2016年发布，是当前标注质量较高的数据集之一。

共有2000张自拍人像图像，1700训练，300测试，数据的下载链接：https://pan.baidu.com/s/10ntwPCNNpabL9CpC1OEC-g 提取码：kzet， 共1.14G

todo：数据集图片

Portrait Dataset 34427

由北京玩星汇聚科技有限公司高质量标注，原始图片来源于Flickr，百度，淘宝。经过人脸检测和区域裁剪后生成了600 * 800的半身人像。

下载：https://github.com/aisegmentcn/matting_human_datasets

共计14.3 G

### coding

1. BiSeNet: http://github.com/CoinCheung/BiSeNet
2. Portrait Dataset
3. 训练代码：重点观察loss计算，评估部分output和label的处理
4. 推理：耗时统计（torch.cuda.synchronize())

==注意：==

1. Portrait Dataset对标签图片的处理，考虑图像像素是不是严格离散
2. 如果不是严格离散，损失能用cross entropy吗？
3. 不能用cross entropy，接受连续值的损失函数，需要把标签处理成什么形式？
4. BiSeNet model在训练期间的输出有辅助损失，要调整哪里的代码？
5. 分割的IOU计算对预测值和真实值有离散 / 连续的要求吗？
6. 分割背景和人像不平衡，背景很多，人像较少，需要额外处理吗？ 不额外处理会产生什么效果？
