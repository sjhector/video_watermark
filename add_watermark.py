#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
快速添加水印工具 - 动态随机移动水印
支持两种水印样式：平滑移动 和 跳跃式移动

Copyright (c) 2026, Video Watermark Project
License: BSD-3-Clause (see LICENSE file)

使用方法：
1. 修改下面的配置参数
2. 运行：python add_watermark.py

或命令行：
python add_watermark.py <视频路径> <水印文字> <样式>
"""
from movie import create_moving_watermark, create_jumping_watermark
import sys
import os


# ==================== 配置区域 ====================
# 修改这里的参数来快速使用

INPUT_VIDEO = r"F:\Code\Test\moviepy\assets\video1.mp4"  # 输入视频路径
WATERMARK_TEXT = "防盗水印"                               # 水印文字
STYLE = "smooth"                                          # 'smooth'(平滑) 或 'jump'(跳跃)

# 高级设置（可选）
SETTINGS = {
    "fontsize": 60,           # 字体大小
    "color": "yellow",        # 颜色：yellow, white, red, blue 等
    "opacity": 0.7,           # 透明度：0-1
    "interval": 2             # 移动间隔（秒）
}

# ==================================================


def add_watermark(input_video, watermark_text="水印", style="smooth", **settings):
    """
    为视频添加动态随机移动水印
    
    参数:
    - input_video: 输入视频路径
    - watermark_text: 水印文字
    - style: 'smooth'(平滑移动) 或 'jump'(跳跃式)
    - settings: 高级设置（fontsize, color, opacity, interval）
    """
    
    if not os.path.exists(input_video):
        print(f"✗ 错误: 找不到视频 '{input_video}'")
        return False
    
    # 生成输出文件名
    base_name = os.path.splitext(os.path.basename(input_video))[0]
    output_dir = os.path.dirname(input_video) if os.path.dirname(input_video) else "."
    output_video = os.path.join(output_dir, f"{base_name}_watermark.mp4")
    
    # 显示信息
    print(f"\n{'='*60}")
    print(f" 添加动态随机移动水印")
    print(f"{'='*60}")
    print(f"输入: {os.path.basename(input_video)}")
    print(f"输出: {os.path.basename(output_video)}")
    print(f"水印: {watermark_text}")
    print(f"样式: {'平滑移动' if style == 'smooth' else '跳跃式移动'}")
    print(f"设置: 字体{settings.get('fontsize', 60)} | "
          f"{settings.get('color', 'yellow')} | "
          f"透明度{settings.get('opacity', 0.7)} | "
          f"间隔{settings.get('interval', 2)}秒")
    print(f"{'='*60}\n")
    
    try:
        if style == "smooth":
            create_moving_watermark(
                video_path=input_video,
                output_path=output_video,
                watermark_text=watermark_text,
                fontsize=settings.get('fontsize', 60),
                color=settings.get('color', 'yellow'),
                opacity=settings.get('opacity', 0.7),
                duration_per_position=settings.get('interval', 2)
            )
        elif style == "jump":
            create_jumping_watermark(
                video_path=input_video,
                output_path=output_video,
                watermark_text=watermark_text,
                fontsize=settings.get('fontsize', 55),
                color=settings.get('color', 'white'),
                opacity=settings.get('opacity', 0.6),
                jump_interval=settings.get('interval', 1.5)
            )
        else:
            print(f"✗ 错误: 未知样式 '{style}'")
            print("  支持: 'smooth' (平滑) 或 'jump' (跳跃)")
            return False
        
        print(f"\n{'='*60}")
        print(f"✓ 完成！水印视频已保存")
        print(f"  {output_video}")
        print(f"{'='*60}\n")
        return True
        
    except Exception as e:
        print(f"\n✗ 处理失败: {e}\n")
        return False


if __name__ == "__main__":
    # 从命令行参数读取（优先级高于配置）
    video = INPUT_VIDEO
    text = WATERMARK_TEXT
    style = STYLE
    
    if len(sys.argv) > 1:
        video = sys.argv[1]
    if len(sys.argv) > 2:
        text = sys.argv[2]
    if len(sys.argv) > 3:
        style = sys.argv[3]
    
    # 执行
    success = add_watermark(video, text, style, **SETTINGS)
    
    # 使用说明
    if not success or len(sys.argv) == 1:
        print("\n" + "="*60)
        print("💡 使用方法")
        print("="*60)
        print("方式1 - 修改脚本配置:")
        print("  编辑此文件顶部的配置区域，然后运行")
        print("  python add_watermark.py")
        print()
        print("方式2 - 命令行参数:")
        print("  python add_watermark.py <视频> <水印> <样式>")
        print()
        print("示例:")
        print("  python add_watermark.py video.mp4 '版权所有' smooth")
        print("  python add_watermark.py video.mp4 '防盗水印' jump")
        print("="*60)

