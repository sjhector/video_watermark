# 使用示例

## 快速开始

### 方式1：修改配置运行

编辑 `add_watermark.py` 文件：

```python
# 配置区域
INPUT_VIDEO = r"F:\Code\Test\moviepy\assets\video1.mp4"
WATERMARK_TEXT = "我的水印"
STYLE = "smooth"  # smooth 或 jump

SETTINGS = {
    "fontsize": 60,
    "color": "yellow",
    "opacity": 0.7,
    "interval": 2
}
```

然后运行：
```bash
python add_watermark.py
```

### 方式2：命令行快速使用

```bash
# 平滑移动水印
python add_watermark.py video.mp4 "版权所有" smooth

# 跳跃式水印
python add_watermark.py video.mp4 "防盗水印" jump
```

## 完整代码示例

### 示例1：基础使用

```python
from movie import create_moving_watermark

create_moving_watermark(
    video_path="input.mp4",
    output_path="output.mp4",
    watermark_text="我的水印"
)
```

### 示例2：自定义样式

```python
from movie import create_jumping_watermark

create_jumping_watermark(
    video_path="input.mp4",
    output_path="output.mp4",
    watermark_text="© 2026 版权所有",
    fontsize=70,
    color='red',
    opacity=0.8,
    jump_interval=1
)
```

### 示例3：批量处理

```python
from movie import create_moving_watermark
import os

# 批量处理文件夹中的视频
video_folder = "videos"
output_folder = "watermarked"

os.makedirs(output_folder, exist_ok=True)

for video_file in os.listdir(video_folder):
    if video_file.endswith('.mp4'):
        input_path = os.path.join(video_folder, video_file)
        output_path = os.path.join(output_folder, f"wm_{video_file}")
        
        print(f"处理: {video_file}")
        create_moving_watermark(
            video_path=input_path,
            output_path=output_path,
            watermark_text="我的水印",
            fontsize=60,
            color='yellow',
            opacity=0.7
        )
        print(f"完成: {output_path}\n")
```

### 示例4：根据视频时长调整

```python
from movie import create_moving_watermark
from moviepy import VideoFileClip

def add_smart_watermark(video_path, output_path):
    """根据视频时长智能调整水印间隔"""
    
    # 获取视频时长
    video = VideoFileClip(video_path)
    duration = video.duration
    video.close()
    
    # 根据时长调整间隔
    if duration < 30:  # 短视频
        interval = 1
    elif duration < 300:  # 5分钟以内
        interval = 2
    else:  # 长视频
        interval = 3
    
    print(f"视频时长: {duration:.1f}秒, 水印间隔: {interval}秒")
    
    create_moving_watermark(
        video_path=video_path,
        output_path=output_path,
        watermark_text="智能水印",
        duration_per_position=interval
    )

# 使用
add_smart_watermark("video.mp4", "output.mp4")
```

### 示例5：多行水印

```python
from movie import create_moving_watermark

create_moving_watermark(
    video_path="input.mp4",
    output_path="output.mp4",
    watermark_text="版权所有\n© 2026",  # 使用 \n 换行
    fontsize=50,
    color='white',
    opacity=0.7
)
```

## 参数组合推荐

### 适合教学视频
```python
{
    "fontsize": 45,
    "color": "white",
    "opacity": 0.5,
    "interval": 3
}
```

### 适合商业保护
```python
{
    "fontsize": 70,
    "color": "yellow",
    "opacity": 0.8,
    "interval": 1.5
}
```

### 适合品牌推广
```python
{
    "fontsize": 60,
    "color": "red",
    "opacity": 0.6,
    "interval": 2
}
```

### 适合不显眼标记
```python
{
    "fontsize": 35,
    "color": "white",
    "opacity": 0.3,
    "interval": 4
}
```

## 颜色选项

常用颜色名称：
- `'white'` - 白色
- `'yellow'` - 黄色
- `'red'` - 红色
- `'blue'` - 蓝色
- `'green'` - 绿色
- `'black'` - 黑色
- `'orange'` - 橙色
- `'purple'` - 紫色

也可以使用RGB值：
```python
color=(255, 200, 0)  # 自定义橙黄色
```

## 常见问题

**Q: 如何让水印移动更快？**
A: 减小 `interval` 参数值（如设为 1 或 0.5）

**Q: 如何让水印更显眼？**
A: 增大 `fontsize` 和 `opacity` 值

**Q: 如何处理多个视频？**
A: 参考示例3的批量处理代码

**Q: 输出文件在哪？**
A: 默认与输入视频同目录，文件名为 `原名_watermark.mp4`
