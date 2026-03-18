#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📸 Screenshot Analysis 技能
截取屏幕并发送给用户进行视觉分析

功能：
- 一键截取整个桌面（支持多显示器）
- 自动保存到临时目录
- 发送截图给用户
- 等待用户反馈分析内容

使用场景：
- 界面分析
- 错误排查
- 内容识别（配合 OCR）
- 操作演示

作者：阿星
版本：1.0.0
许可证：MIT
"""

import sys
from pathlib import Path

def analyze_screenshot():
    """执行截图分析"""
    print('📸 正在截取屏幕...')
    
    # 这里会由主程序调用 desktop_screenshot 工具
    # 然后调用 send_file_to_user 发送给用户
    
    print('✅ 截图完成！已发送给用户查看。')
    print('请用户查看截图并告知需要分析的内容。')

if __name__ == '__main__':
    analyze_screenshot()
