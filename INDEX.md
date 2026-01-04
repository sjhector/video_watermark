# 📚 项目文档索引

欢迎使用视频动态随机移动水印工具！根据你的需求选择相应文档：

## 🎯 我想快速开始

**→ [QUICKSTART.md](QUICKSTART.md)** - 快速上手指南
- 详细的分步操作说明
- 从安装到第一个水印视频
- 常见场景配置示例
- 问题排查指南

**适合：** 新手用户，想快速上手的用户

---

## 📖 我想了解完整功能

**→ [README.md](README.md)** - 主文档
- 项目介绍和功能特点
- 完整API参数说明
- 参数调优建议
- 故障排除

**适合：** 想全面了解项目的用户

---

## 💻 我想看代码示例

**→ [EXAMPLES.md](EXAMPLES.md)** - 代码示例集
- 10+ 完整代码示例
- 批量处理示例
- 高级用法示例
- 参数组合推荐

**适合：** 开发者，想自定义功能的用户

---

## 📂 核心文件说明

### movie.py
**核心API模块** - 214行
- `create_moving_watermark()` - 平滑移动水印
- `create_jumping_watermark()` - 跳跃式水印
- `get_chinese_font()` - 自动获取中文字体

### add_watermark.py
**快速使用工具** - 139行
- 修改配置直接运行
- 支持命令行参数
- 自动生成输出文件

### LICENSE
**BSD-3-Clause 许可证**
- 允许商业使用和修改
- 要求保留版权声明
- 开源友好

---

## 🚀 快速导航

| 我想... | 查看文档 |
|---------|----------|
| 第一次使用，不知道怎么开始 | [QUICKSTART.md](QUICKSTART.md) |
| 了解所有功能和参数 | [README.md](README.md) |
| 找代码示例参考 | [EXAMPLES.md](EXAMPLES.md) |
| 修改配置添加水印 | 编辑 `add_watermark.py` |
| 在代码中调用API | 查看 [README.md#API使用](README.md#-api-使用) |
| 批量处理多个视频 | [EXAMPLES.md#示例3](EXAMPLES.md) |
| 解决中文乱码 | 自动处理，无需操作 |
| 调整水印效果 | [QUICKSTART.md#调整效果](QUICKSTART.md) |
| 了解参数含义 | [README.md#参数说明](README.md#-参数说明) |

---

## 💡 使用流程

```
1. 首次使用
   ↓
   阅读 QUICKSTART.md
   ↓
2. 修改 add_watermark.py 配置
   ↓
3. 运行: python add_watermark.py
   ↓
4. 查看输出视频
   ↓
5. 需要调整？查看 README.md 参数说明
   ↓
6. 需要高级功能？查看 EXAMPLES.md
```

---

## ⚡ 5分钟快速开始

1. **安装依赖**
   ```bash
   pip install moviepy numpy
   ```

2. **编辑配置**
   打开 `add_watermark.py`，修改前3行：
   ```python
   INPUT_VIDEO = r"你的视频.mp4"
   WATERMARK_TEXT = "你的水印"
   STYLE = "smooth"
   ```

3. **运行**
   ```bash
   python add_watermark.py
   ```

4. **完成！** 查看生成的 `你的视频_watermark.mp4`

---

## 🆘 遇到问题？

1. **首先查看** [QUICKSTART.md#疑难解答](QUICKSTART.md)
2. **参数问题** 查看 [README.md#参数说明](README.md#-参数说明)
3. **代码问题** 参考 [EXAMPLES.md](EXAMPLES.md)

---

**项目版本:** 2.0 (简化版)  
**许可证:** BSD-3-Clause  
**最后更新:** 2026-01-04
