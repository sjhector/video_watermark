"""
测试水印底部截断修复
"""
from movie import create_moving_watermark
import os

# 测试视频路径
test_video = r"F:\Code\Test\moviepy\assets\video1.mp4"

if os.path.exists(test_video):
    print("="*60)
    print(" 测试水印底部截断修复")
    print("="*60)
    print(f"\n正在测试视频: {os.path.basename(test_video)}")
    print("\n测试内容:")
    print("  1. 中文水印: '我的水印'")
    print("  2. 英文水印: 'my shuiyin'")
    print("\n修复措施:")
    print("  ✓ 添加 margin=(10, 10) 边距")
    print("  ✓ 宽度增加 10% 安全边距")
    print("  ✓ 高度增加 20% 安全边距")
    print("\n" + "="*60)
    
    # 测试1: 中文水印
    print("\n[测试 1/2] 生成中文水印视频...")
    create_moving_watermark(
        video_path=test_video,
        output_path="test_chinese_fixed.mp4",
        watermark_text="我的水印",
        fontsize=60,
        color='yellow',
        opacity=0.7,
        duration_per_position=2
    )
    print("✓ 中文水印视频已生成: test_chinese_fixed.mp4")
    
    # 测试2: 英文水印
    print("\n[测试 2/2] 生成英文水印视频...")
    create_moving_watermark(
        video_path=test_video,
        output_path="test_english_fixed.mp4",
        watermark_text="my shuiyin",
        fontsize=60,
        color='yellow',
        opacity=0.7,
        duration_per_position=2
    )
    print("✓ 英文水印视频已生成: test_english_fixed.mp4")
    
    print("\n" + "="*60)
    print("✓ 测试完成！")
    print("="*60)
    print("\n请检查以下文件，确认水印底部不再被截断:")
    print("  - test_chinese_fixed.mp4")
    print("  - test_english_fixed.mp4")
    print("\n如果仍有问题，可以尝试:")
    print("  1. 增大 margin 值（修改 movie.py 中的 margin=(10, 10)）")
    print("  2. 增大 txt_height 倍数（修改 1.2 为 1.3 或更大）")
    print("  3. 减小字体大小 fontsize")
    
else:
    print(f"✗ 找不到测试视频: {test_video}")
    print("请修改脚本中的 test_video 路径")
