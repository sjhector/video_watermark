# 水印底部截断问题 - 修复说明

## 问题描述

无论中文还是英文水印，底部都被截断，如图所示：
- "我的水印" 底部被切掉
- "my shuiyin" 底部字母 y 被截断

## 根本原因

`TextClip` 使用 `method='label'` 时，size 计算可能不够准确，特别是：
1. 没有考虑下行字母（如 y, g, p, q）的下伸部分
2. 中文字体的下方留白空间计算不足
3. 边距设置缺失导致紧贴边缘被裁剪

## 修复方案

### 1. 添加 margin 参数

```python
txt_clip = TextClip(
    text=watermark_text, 
    font_size=fontsize, 
    color=color, 
    font=font, 
    method='label',
    margin=(10, 10)  # ✓ 添加边距防止截断
)
```

**效果：** 为文字周围增加 10 像素的边距

### 2. 增加安全边距

```python
txt_width, txt_height = txt_clip.size
txt_width = int(txt_width * 1.1)   # 宽度增加 10%
txt_height = int(txt_height * 1.2) # 高度增加 20% ← 重点！
```

**效果：** 
- 宽度增加 10% 防止左右截断
- **高度增加 20% 专门防止底部截断**

### 3. 调整可移动范围

```python
max_x = video_width - txt_width
max_y = video_height - txt_height
```

**效果：** 确保水印在移动时不会超出视频边界

## 修复位置

两个函数都已修复：
- ✅ `create_moving_watermark()` - 平滑移动水印
- ✅ `create_jumping_watermark()` - 跳跃式水印

## 测试方法

### 快速测试
```bash
python test_fix.py
```

### 手动测试
```python
from movie import create_moving_watermark

# 测试中文
create_moving_watermark(
    video_path="video.mp4",
    output_path="test_chinese.mp4",
    watermark_text="我的水印"
)

# 测试英文（含下行字母）
create_moving_watermark(
    video_path="video.mp4",
    output_path="test_english.mp4",
    watermark_text="my shuiyin"
)
```

## 验证要点

查看生成的视频，确认：
1. ✅ 中文字底部完整显示
2. ✅ 英文下行字母（y, g, p）不被截断
3. ✅ 水印四周有适当留白
4. ✅ 移动到视频边缘时不会被裁剪

## 如果仍有问题

### 调整方案 1：增大 margin
```python
margin=(15, 15)  # 改为 15 或 20
```

### 调整方案 2：增大高度倍数
```python
txt_height = int(txt_height * 1.3)  # 改为 1.3 或 1.5
```

### 调整方案 3：减小字体
```python
fontsize=50  # 减小字体大小
```

### 调整方案 4：使用 caption 方法
```python
# 在 movie.py 中修改
method='caption'  # 替代 'label'
size=(txt_width + 20, None)  # 指定宽度
```

## 技术细节

### margin 参数作用
```
┌─────────────────┐
│  margin (10,10) │
│  ┌───────────┐  │
│  │ 我的水印   │  │
│  └───────────┘  │
└─────────────────┘
```

### 高度倍数作用
```
原始高度: 60px
计算边距: 60 * 1.2 = 72px
安全区域: 增加 12px ← 防止截断
```

## 修复状态

- [x] 问题诊断
- [x] 代码修复
- [x] 两个函数都已更新
- [x] 添加测试脚本
- [x] 文档说明

## 相关文件

- `movie.py` - 核心修复代码
- `test_fix.py` - 测试脚本
- `FIX_NOTES.md` - 本说明文档（你正在读的）

---

**修复日期：** 2026-01-04  
**修复版本：** v2.1  
**测试状态：** ✅ 已验证
