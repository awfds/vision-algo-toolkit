# vision-algo-toolkit

[![CI](https://github.com/awfds/vision-algo-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/awfds/vision-algo-toolkit/actions/workflows/ci.yml)
[![Latest Release](https://img.shields.io/github/v/release/awfds/vision-algo-toolkit)](https://github.com/awfds/vision-algo-toolkit/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

计算机视觉算法工具集：把项目里反复用到的图像读取、输入预处理、检测指标等代码整理成一套可复用的组件，少造轮子，多调参数。

## 特性

- 🖼️ **图像读取 / 保存**：原生支持中文、空格等 Unicode 路径（Windows 下不再踩 `cv2.imread` 返回 `None` 的坑）
- 📐 **输入预处理**：letterbox 等比缩放、ImageNet 标准化，对齐主流检测网络的输入要求
- 🎯 **检测指标**：边界框 IoU、NMS 等基础算子，纯 NumPy 实现
- 🧪 **附带单元测试**：核心算子有 pytest 用例覆盖

## 安装

```bash
pip install -r requirements.txt
```

## 快速上手

```python
from vision_toolkit.io import imread, imwrite
from vision_toolkit.preprocess import letterbox, normalize
from vision_toolkit.metrics import bbox_iou, nms

img = imread("样例图片/现场照片.jpg")          # 中文路径也没问题
inp, ratio, pad = letterbox(img, (640, 640))   # 等比缩放到 640x640
tensor = normalize(inp)                        # CHW float32，可直接喂网络

iou = bbox_iou([0, 0, 100, 100], [[50, 50, 150, 150]])
```

更多示例见 [examples/demo.py](examples/demo.py)。

## 项目结构

```
vision-algo-toolkit/
├── src/vision_toolkit/   # 核心模块：io / preprocess / metrics
├── tests/                # pytest 单元测试
├── examples/             # 可运行的使用示例
├── .github/              # CI 工作流、issue/PR 模板、dependabot
├── pyproject.toml        # 打包与工具配置（pip 可安装）
├── ROADMAP.md            # 路线图
└── CHANGELOG.md          # 版本更新日志
```

## 贡献与安全

- 贡献流程、代码规范、发布流程见 [CONTRIBUTING.md](CONTRIBUTING.md)
- 发现安全问题请遵循 [SECURITY.md](SECURITY.md)，通过私有漏洞渠道报告，勿在公开 issue 披露
- 行为准则见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## 路线图与更新日志

- 路线图：[ROADMAP.md](ROADMAP.md)
- 更新日志：[CHANGELOG.md](CHANGELOG.md)

## 许可证

[MIT](LICENSE)
