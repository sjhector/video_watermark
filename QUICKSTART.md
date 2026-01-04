# 快速上手指南

## 第一步：确认环境

```bash
# 确认Python已安装（需要3.7+）
python --version

# 安装依赖
pip install moviepy numpy
```

## 第二步：准备视频

将需要添加水印的视频放到合适的位置，例如：
```
F:\videos\my_video.mp4
```

## 第三步：添加水印

### 最简单的方法

1. 打开 `add_watermark.py` 文件
2. 找到配置区域（在文件顶部）
3. 修改这几行：

```python
INPUT_VIDEO = r"F:\videos\my_video.mp4"  # 改成你的视频路径
WATERMARK_TEXT = "我的水印"                # 改成你想要的文字
STYLE = "smooth"                          # smooth(平滑) 或 jump(跳跃)
```

4. 保存文件
5. 运行：

```bash
python add_watermark.py
```

6. 等待处理完成，输出视频会生成在同一目录下

## 第四步：查看结果

输出文件名格式：`原文件名_watermark.mp4`

例如：
- 输入：`my_video.mp4`
- 输出：`my_video_watermark.mp4`

## 常用场景

### 场景1：教学视频防盗

```python
INPUT_VIDEO = r"F:\videos\lesson.mp4"
WATERMARK_TEXT = "仅供学习使用"
STYLE = "smooth"
SETTINGS = {
    "fontsize": 50,
    "color": "white",
    "opacity": 0.5,
    "interval": 3
}
```

### 场景2：商业视频强防护

```python
INPUT_VIDEO = r"F:\videos\product.mp4"
WATERMARK_TEXT = "© 公司名称"
STYLE = "jump"
SETTINGS = {
    "fontsize": 70,
    "color": "yellow",
    "opacity": 0.8,
    "interval": 1.5
}
```

### 场景3：品牌宣传

```python
INPUT_VIDEO = r"F:\videos\promo.mp4"
WATERMARK_TEXT = "品牌LOGO"
STYLE = "smooth"
SETTINGS = {
    "fontsize": 60,
    "color": "red",
    "opacity": 0.6,
    "interval": 2
}
```

## 调整效果

### 水印太大/太小？
修改 `fontsize` 值：
- 更小：30-40
- 中等：50-60（推荐）
- 更大：70-80

### 水印太显眼/不够明显？
修改 `opacity` 值（0-1之间）：
- 更透明：0.3-0.5
- 适中：0.6-0.7（推荐）
- 更明显：0.8-1.0

### 水印移动太快/太慢？
修改 `interval` 值（秒）：
- 更快：1-1.5
- 适中：2-3（推荐）
- 更慢：4-5

### 更换颜色？
修改 `color` 值：
- 白色：`"white"`
- 黄色：`"yellow"`（推荐，最醒目）
- 红色：`"red"`
- 蓝色：`"blue"`

## 命令行快速使用

如果不想修改文件，可以直接在命令行传参数：

```bash
# 语法
python add_watermark.py <视频路径> <水印文字> <样式>

# 示例
python add_watermark.py video.mp4 "我的水印" smooth
python add_watermark.py video.mp4 "防盗水印" jump
```

## 疑难解答

### 问题：找不到视频文件

**症状：** 提示"找不到视频文件"

**解决：**
1. 确认视频路径正确
2. 使用绝对路径（完整路径）
3. 路径前加 `r`，例如：`r"F:\videos\video.mp4"`

### 问题：中文乱码

**症状：** 水印显示方块或问号

**解决：** 脚本已自动处理，使用系统中文字体。如仍有问题：
1. 确认Windows系统中有微软雅黑字体
2. 或使用英文/数字水印

### 问题：处理速度慢

**症状：** 等待时间很长

**解决：** 这是正常的，视频处理需要时间
- 短视频（1-2分钟）：约1-2分钟
- 中等视频（5-10分钟）：约5-10分钟
- 长视频（30分钟+）：可能需要更长时间

可以先用短视频测试效果。

### 问题：程序报错

**症状：** 出现错误提示

**可能原因：**
1. 没有安装依赖：运行 `pip install moviepy numpy`
2. 视频格式不支持：尝试转换为MP4格式
3. 磁盘空间不足：确保有足够空间

## 进阶使用

想要更多控制？查看这些文档：
- `EXAMPLES.md` - 详细代码示例
- `README.md` - 完整API文档

## 需要帮助？

1. 先查看 `README.md` 的故障排除部分
2. 查看 `EXAMPLES.md` 寻找类似的使用场景
3. 检查配置参数是否正确

祝使用愉快！🎉
