"""网络输入预处理：letterbox 缩放与标准化。"""

from __future__ import annotations

import cv2
import numpy as np

__all__ = ["letterbox", "normalize"]


def letterbox(
    image: np.ndarray,
    new_shape: tuple[int, int] | int = (640, 640),
    color: tuple[int, int, int] = (114, 114, 114),
):
    """等比缩放图像至目标尺寸，不足部分用常量填充。

    Args:
        image: 输入图像（HWC）。
        new_shape: 目标 (高, 宽)；传单个 int 时按正方形处理。
        color: 填充颜色（BGR）。

    Returns:
        ``(resized, ratio, padding)``——处理后的图像、宽高缩放比、
        左右 / 上下的半宽填充像素。
    """
    h, w = image.shape[:2]
    if isinstance(new_shape, int):
        new_shape = (new_shape, new_shape)

    r = min(new_shape[0] / h, new_shape[1] / w)
    new_unpad = (round(w * r), round(h * r))
    resized = cv2.resize(image, new_unpad, interpolation=cv2.INTER_LINEAR)

    dw, dh = new_shape[1] - new_unpad[0], new_shape[0] - new_unpad[1]
    dw, dh = dw / 2, dh / 2
    top, bottom = round(dh - 0.1), round(dh + 0.1)
    left, right = round(dw - 0.1), round(dw + 0.1)
    padded = cv2.copyMakeBorder(
        resized, top, bottom, left, right, cv2.BORDER_CONSTANT, value=color
    )
    return padded, (r, r), (dw, dh)


def normalize(
    image: np.ndarray,
    mean: tuple[float, float, float] = (0.485, 0.456, 0.406),
    std: tuple[float, float, float] = (0.229, 0.224, 0.225),
) -> np.ndarray:
    """BGR uint8 图像转 CHW float32，并按均值 / 方差标准化。

    与 PyTorch 预训练模型常用的 ImageNet 统计量对齐（注意输入是 BGR，
    与训练时的 RGB 顺序相反，但对同一组统计量做标准化即可，工程上通用）。
    """
    img = image[:, :, ::-1].astype(np.float32) / 255.0
    mean_arr = np.array(mean, dtype=np.float32).reshape(1, 1, 3)
    std_arr = np.array(std, dtype=np.float32).reshape(1, 1, 3)
    img = (img - mean_arr) / std_arr
    return np.ascontiguousarray(img.transpose(2, 0, 1))
