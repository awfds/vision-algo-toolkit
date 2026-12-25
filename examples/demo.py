"""快速体验 vision-toolkit 的三个核心模块。

运行：py examples/demo.py
"""

from pathlib import Path
import sys
import tempfile

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from vision_toolkit.io import imread, imwrite  # noqa: E402
from vision_toolkit.metrics import bbox_iou, nms  # noqa: E402
from vision_toolkit.preprocess import letterbox, normalize  # noqa: E402


def main() -> None:
    # 1. io：生成一张渐变图，走中文路径写读一轮
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    img[:] = np.linspace(0, 255, 640, dtype=np.uint8)[None, :, None]

    with tempfile.TemporaryDirectory(suffix="-临时目录") as tmp:
        path = Path(tmp) / "样例图片.jpg"
        assert imwrite(path, img), "写入失败"
        loaded = imread(path)
        assert loaded is not None and loaded.shape == img.shape
        print(f"[io]     中文路径写读成功 {path.name}, shape={loaded.shape}")

    # 2. preprocess：letterbox + 标准化
    padded, ratio, pad = letterbox(loaded, (640, 640))
    tensor = normalize(padded)
    print(f"[prep]   letterbox ratio={ratio[0]:.3f}, pad={pad}, tensor={tensor.shape} {tensor.dtype}")

    # 3. metrics：IoU + NMS
    boxes = np.array([[0, 0, 100, 100], [10, 10, 110, 110], [300, 300, 400, 400]])
    scores = np.array([0.9, 0.75, 0.6])
    print(f"[metric] IoU[0] vs others = {bbox_iou(boxes[0], boxes[1:]).round(3).tolist()}")
    print(f"[metric] NMS 保留框下标 = {nms(boxes, scores, iou_threshold=0.5)}")


if __name__ == "__main__":
    main()
