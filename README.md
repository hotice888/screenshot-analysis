# 📸 Screenshot Analysis (截图分析技能)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/hotice888/screenshot-analysis)

快速截取屏幕截图并发送给用户，支持视觉分析和内容识别。

## ✨ 功能特性

- 📸 **一键截图** - 截取整个桌面（支持多显示器）
- 📤 **自动发送** - 截图后立即发送给用户
- 🗑️ **临时文件管理** - 自动保存到临时目录，可快速清理
- 🔒 **隐私保护** - 敏感信息可模糊处理（可选）

## 📦 安装

```bash
clawdhub install hotice888/screenshot-analysis
```

## 💡 使用示例

### 自动触发
当用户说：
- "帮我截个图"
- "截取屏幕"
- "看看现在的界面"
- "截屏分析一下"

技能会自动执行截图并发送！

### 工作流程
```
用户请求 → 截图 → 保存到临时目录 → 发送给用户 → 等待分析反馈
```

## 🔧 配置

### 截图保存位置
```
C:\Users\Administrator\.copaw\archive_临时归档\screenshots\
```

### 文件命名
```
screenshot_YYYYMMDD_HHMMSS.png
```

### 清理策略
- 保留 24 小时
- 手动清理：删除目录下所有文件

## 🛠️ 技术细节

### 依赖工具
- `desktop_screenshot` - 截取屏幕截图
- `send_file_to_user` - 发送文件给用户

### 文件结构
```
screenshot-analysis/
├── SKILL.md               # 技能说明
├── README.md              # 使用指南
├── skill.json             # 技能元数据
└── screenshot_analysis.py # 执行脚本
```

### 截图参数
- **格式**: PNG（无损压缩）
- **质量**: 100%
- **多显示器**: 支持
- **窗口截图**: 可选

## ⚠️ 注意事项

1. **及时清理临时文件** - 截图占用磁盘空间（1-5MB/张）
2. **保护隐私** - 截图前隐藏敏感信息
3. **性能影响** - 高分辨率截图需 1-2 秒

## 📚 完整文档

查看 [SKILL.md](SKILL.md) 了解更多详细信息。

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**维护者**: 阿星 (hotice888)  
**版本**: 1.0.0  
**更新**: 2026-03-18  
**GitHub**: https://github.com/hotice888/screenshot-analysis
