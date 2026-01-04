# 视频动态随机移动水印

> 📋 **文档导航：** [快速开始](QUICKSTART.md) | [代码示例](EXAMPLES.md) | [完整索引](INDEX.md)

为视频添加动态随机移动的水印，有效防止视频被盗用。支持平滑移动和跳跃式两种水印样式，自动识别中文字体。

## ✨ 功能特点

- 🎯 **平滑移动水印**: 水印在位置间平滑过渡，视觉效果自然
- ⚡ **跳跃式水印**: 水印瞬间切换位置，防盗效果更强
- 🎨 **自定义样式**: 支持文字、颜色、字体、大小、透明度
- 🈳 **中文支持**: 自动识别系统中文字体（微软雅黑/黑体/宋体）
- 🚀 **简单易用**: 修改配置即可运行，无需编程知识

## 📦 项目文件

```
moviepy/
├── movie.py              # 核心API - 水印功能实现
├── add_watermark.py      # 快速工具 - 一键添加水印
├── LICENSE               # BSD-3-Clause 许可证
├── README.md            # 使用文档（本文件）
├── EXAMPLES.md          # 详细示例和代码参考
└── assets/              # 视频资源文件夹
```

**核心文件说明：**
- `movie.py` - 提供两个核心函数：`create_moving_watermark()` 和 `create_jumping_watermark()`
- `add_watermark.py` - 快速使用工具，修改配置即可运行
- `EXAMPLES.md` - 包含完整的代码示例和参数组合建议
- `LICENSE` - BSD-3-Clause 开源许可证

## 🚀 快速开始

> 💡 **新手？** 查看 [快速上手指南 (QUICKSTART.md)](QUICKSTART.md) 获得详细的分步指导

### 1. 安装依赖

```bash
pip install moviepy numpy
```

### 2. 使用快速工具

**方式一：修改配置**
```python
# 编辑 add_watermark.py 文件顶部配置区域
INPUT_VIDEO = r"F:\Code\Test\moviepy\assets\video1.mp4"
WATERMARK_TEXT = "我的水印"
STYLE = "smooth"  # smooth(平滑) 或 jump(跳跃)

# 运行
python add_watermark.py
```

**方式二：命令行**
```bash
# 基本用法
python add_watermark.py video.mp4 "版权所有" smooth

# 跳跃式水印
python add_watermark.py video.mp4 "防盗水印" jump
```

## 📖 API 使用

> 📚 **更多示例？** 查看 [代码示例文档 (EXAMPLES.md)](EXAMPLES.md) 获取完整示例和最佳实践

如需在自己的代码中使用，导入核心API：

```python
from movie import create_moving_watermark, create_jumping_watermark

# 平滑移动水印
create_moving_watermark(
    video_path="input.mp4",
    output_path="output.mp4",
    watermark_text="我的水印",
    fontsize=60,
    color='yellow',
    opacity=0.7,
    duration_per_position=2  # 每2秒移动一次
)

# 跳跃式水印
create_jumping_watermark(
    video_path="input.mp4",
    output_path="output.mp4",
    watermark_text="防盗水印",
    fontsize=55,
    color='white',
    opacity=0.6,
    jump_interval=1.5  # 每1.5秒跳跃一次
)
```

## 🎛️ 参数说明

### create_moving_watermark() - 平滑移动

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| video_path | str | 必填 | 输入视频路径 |
| output_path | str | 必填 | 输出视频路径 |
| watermark_text | str | "水印" | 水印文字 |
| fontsize | int | 50 | 字体大小 |
| color | str | 'white' | 颜色(white/yellow/red/blue等) |
| font | str | None | 字体路径(None自动选择中文字体) |
| opacity | float | 0.5 | 透明度(0-1) |
| duration_per_position | float | 2 | 每个位置停留时间(秒) |

### create_jumping_watermark() - 跳跃式

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| video_path | str | 必填 | 输入视频路径 |
| output_path | str | 必填 | 输出视频路径 |
| watermark_text | str | "水印" | 水印文字 |
| fontsize | int | 50 | 字体大小 |
| color | str | 'white' | 颜色 |
| font | str | None | 字体路径(None自动选择) |
| opacity | float | 0.5 | 透明度(0-1) |
| jump_interval | float | 1.5 | 跳跃间隔时间(秒) |

## ⚙️ 参数调优建议

### 透明度 (opacity)
- **0.3-0.5**: 低调不显眼，不影响观看体验
- **0.6-0.7**: 中等，平衡防盗和观看
- **0.8-1.0**: 明显，强防盗效果

### 移动间隔
- **1-2秒**: 快速移动，防盗强但可能干扰观看
- **2-4秒**: 适中，**推荐使用**
- **5秒+**: 移动缓慢，观看体验好但防盗较弱

### 字体大小
- **30-40**: 小型水印，不显眼
- **50-60**: 中等，**推荐**
- **70+**: 大型水印，强防盗

## 💡 使用场景

- ✅ 视频版权保护
- ✅ 防止视频盗用
- ✅ 视频内容标记
- ✅ 品牌推广水印
- ✅ 学习资料标注

## 🔧 故障排除

**问题：中文显示乱码**
- 解决：脚本已自动处理，会使用系统中文字体

**问题：水印不显示**
- 检查透明度是否过低
- 尝试更换颜色(如黄色、白色)

**问题：处理速度慢**
- 正常现象，视频处理需要时间
- 可先用短视频测试效果

**问题：找不到字体**
- 确保Windows系统中有微软雅黑/黑体/宋体
- 或手动指定字体路径

## 📝 示例效果

```
原视频 → 添加水印 → 输出视频
video1.mp4 → 平滑移动 → video1_watermark.mp4
           → 跳跃式   → video1_watermark.mp4
```

水印会在视频播放过程中随机移动到不同位置，让截图和录屏变得困难。

## 📄 许可

本项目基于 **BSD-3-Clause** 许可证开源。

### 许可证要点

✅ **允许**：
- 商业使用
- 修改源代码
- 分发（源代码和二进制形式）
- 私人使用

⚠️ **条件**：
- 必须保留版权声明
- 必须包含许可证文本
- 不得使用项目名称或贡献者名称推广衍生产品

🚫 **限制**：
- 无责任保证
- 无明示或暗示的担保

完整许可证文本请查看 [LICENSE](LICENSE) 文件。

---

**Copyright (c) 2026, Video Watermark Project**  
**License:** BSD-3-Clause
