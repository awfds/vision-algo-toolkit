# Changelog

## [v0.1.0] - 2026-12-26

首个版本，把视觉项目里最高频的三块基础能力整理成可复用模块。

### 新增

- `vision_toolkit.io`：图像读取 / 保存，兼容中文、空格等 Unicode 路径（Windows 友好）
- `vision_toolkit.preprocess`：letterbox 等比缩放、ImageNet 标准化（输出 CHW float32）
- `vision_toolkit.metrics`：边界框 IoU、经典 NMS，纯 NumPy 实现
- 单元测试：IoU / NMS 核心用例 6 个（pytest）
- 可运行示例 `examples/demo.py`
