#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Video Watermark - 视频动态随机移动水印

Copyright (c) 2026, Video Watermark Project
License: BSD-3-Clause (see LICENSE file)

This module provides functions to add dynamic random moving watermarks to videos.
"""

from moviepy import VideoFileClip, TextClip, CompositeVideoClip
import numpy as np
import random
import os


def get_chinese_font():
    """
    获取支持中文的字体路径
    优先级: 微软雅黑 > 黑体 > 宋体
    """
    fonts_dir = r'C:\Windows\Fonts'
    
    # 字体优先级列表 (字体文件名, 返回名称)
    font_priority = [
        ('msyh.ttc', r'C:\Windows\Fonts\msyh.ttc'),      # 微软雅黑
        ('simhei.ttf', r'C:\Windows\Fonts\simhei.ttf'),  # 黑体
        ('simsun.ttc', r'C:\Windows\Fonts\simsun.ttc'),  # 宋体
    ]
    
    for font_file, font_path in font_priority:
        if os.path.exists(font_path):
            return font_path
    
    # 如果都找不到，返回 None 使用默认字体
    return None


def create_moving_watermark(video_path, output_path, watermark_text="水印", 
                           fontsize=50, color='white', font=None,
                           opacity=0.5, duration_per_position=2):
    """
    为视频添加动态随机移动的水印
    
    参数:
    - video_path: 输入视频路径
    - output_path: 输出视频路径
    - watermark_text: 水印文字
    - fontsize: 字体大小
    - color: 水印颜色
    - font: 字体（None=自动选择中文字体, 或指定字体路径如 'C:\\Windows\\Fonts\\msyh.ttc'）
    - opacity: 透明度 (0-1)
    - duration_per_position: 每个位置停留的时间（秒）
    """
    
    # 如果没有指定字体，自动选择支持中文的字体
    if font is None:
        font = get_chinese_font()
        print(f"使用字体: {font}")
    
    # 加载视频
    video = VideoFileClip(video_path)
    video_width, video_height = video.size
    video_duration = video.duration
    
    # 创建文本水印 - 添加margin防止文字被截断
    txt_clip = TextClip(
        text=watermark_text, 
        font_size=fontsize, 
        color=color, 
        font=font, 
        method='label',
        margin=(10, 10)  # 添加边距防止截断
    )
    
    # 获取水印尺寸，添加额外的安全边距
    txt_width, txt_height = txt_clip.size
    txt_width = int(txt_width * 1.1)   # 增加10%宽度边距
    txt_height = int(txt_height * 1.2) # 增加20%高度边距，防止底部截断
    
    # 计算可移动范围
    max_x = video_width - txt_width
    max_y = video_height - txt_height
    
    # 生成随机位置序列
    num_positions = int(video_duration / duration_per_position) + 1
    positions = []
    
    for _ in range(num_positions):
        x = random.randint(0, max(0, max_x))
        y = random.randint(0, max(0, max_y))
        positions.append((x, y))
    
    # 定义位置函数：根据时间返回当前位置
    def position_function(t):
        # 计算当前应该在第几个位置
        index = int(t / duration_per_position)
        if index >= len(positions):
            index = len(positions) - 1
        
        # 如果还没到下一个位置，可以添加平滑过渡
        current_pos = positions[index]
        
        # 添加平滑移动效果（可选）
        if index < len(positions) - 1:
            next_pos = positions[index + 1]
            progress = (t % duration_per_position) / duration_per_position
            # 线性插值实现平滑移动
            x = current_pos[0] + (next_pos[0] - current_pos[0]) * progress
            y = current_pos[1] + (next_pos[1] - current_pos[1]) * progress
            return (x, y)
        
        return current_pos
    
    # 设置水印位置和透明度
    txt_clip = txt_clip.with_position(position_function).with_duration(video_duration).with_opacity(opacity)
    
    # 合成视频
    final_video = CompositeVideoClip([video, txt_clip])
    
    # 输出视频
    final_video.write_videofile(output_path, codec='libx264', audio_codec='aac')
    
    # 关闭资源
    video.close()
    txt_clip.close()
    final_video.close()
    
    print(f"水印视频已保存到: {output_path}")


def create_jumping_watermark(video_path, output_path, watermark_text="水印",
                             fontsize=50, color='white', font=None,
                             opacity=0.5, jump_interval=1.5):
    """
    为视频添加跳跃式随机移动的水印（瞬间移动，不平滑过渡）
    
    参数:
    - video_path: 输入视频路径
    - output_path: 输出视频路径
    - watermark_text: 水印文字
    - fontsize: 字体大小
    - color: 水印颜色
    - font: 字体（None=自动选择中文字体, 或指定字体路径）
    - opacity: 透明度 (0-1)
    - jump_interval: 跳跃间隔时间（秒）
    """
    
    # 如果没有指定字体，自动选择支持中文的字体
    if font is None:
        font = get_chinese_font()
        print(f"使用字体: {font}")
    
    # 加载视频
    video = VideoFileClip(video_path)
    video_width, video_height = video.size
    video_duration = video.duration
    
    # 创建文本水印 - 添加margin防止文字被截断
    txt_clip = TextClip(
        text=watermark_text, 
        font_size=fontsize, 
        color=color, 
        font=font, 
        method='label',
        margin=(10, 10)  # 添加边距防止截断
    )
    
    # 获取水印尺寸，添加额外的安全边距
    txt_width, txt_height = txt_clip.size
    txt_width = int(txt_width * 1.1)   # 增加10%宽度边距
    txt_height = int(txt_height * 1.2) # 增加20%高度边距，防止底部截断
    
    # 计算可移动范围
    max_x = video_width - txt_width
    max_y = video_height - txt_height
    
    # 生成随机位置序列
    num_positions = int(video_duration / jump_interval) + 2
    positions = []
    
    for _ in range(num_positions):
        x = random.randint(0, max(0, max_x))
        y = random.randint(0, max(0, max_y))
        positions.append((x, y))
    
    # 定义位置函数：根据时间返回当前位置（跳跃式，无过渡）
    def position_function(t):
        index = int(t / jump_interval)
        if index >= len(positions):
            index = len(positions) - 1
        return positions[index]
    
    # 设置水印位置和透明度
    txt_clip = txt_clip.with_position(position_function).with_duration(video_duration).with_opacity(opacity)
    
    # 合成视频
    final_video = CompositeVideoClip([video, txt_clip])
    
    # 输出视频
    final_video.write_videofile(output_path, codec='libx264', audio_codec='aac')
    
    # 关闭资源
    video.close()
    txt_clip.close()
    final_video.close()
    
    print(f"水印视频已保存到: {output_path}")


# 使用示例
if __name__ == "__main__":
    # 方式1：平滑移动的水印
    # create_moving_watermark(
    #     video_path="input.mp4",
    #     output_path="output_smooth.mp4",
    #     watermark_text="我的水印",
    #     fontsize=60,
    #     color='yellow',
    #     opacity=0.6,
    #     duration_per_position=3
    # )
    
    # 方式2：跳跃式移动的水印
    # create_jumping_watermark(
    #     video_path="input.mp4",
    #     output_path="output_jump.mp4",
    #     watermark_text="我的水印",
    #     fontsize=60,
    #     color='yellow',
    #     opacity=0.6,
    #     jump_interval=2
    # )
    
    print("请取消注释上面的代码来使用水印功能")
    print("\n功能说明：")
    print("1. create_moving_watermark - 平滑移动的水印（位置之间有过渡动画）")
    print("2. create_jumping_watermark - 跳跃式水印（瞬间移动到新位置）")
    print("\n参数说明：")
    print("- video_path: 输入视频文件路径")
    print("- output_path: 输出视频文件路径")
    print("- watermark_text: 水印文字内容")
    print("- fontsize: 字体大小")
    print("- color: 颜色（如 'white', 'yellow', 'red' 等）")
    print("- opacity: 透明度（0-1，0为完全透明，1为完全不透明）")
    print("- duration_per_position/jump_interval: 移动间隔时间（秒）")
