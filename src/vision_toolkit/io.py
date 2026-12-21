"""图像读取与保存工具。

重点解决 Windows 下 ``cv2.imread`` 遇到中文 / 空格等 Unicode 路径
直接返回 ``None`` 的老问题：先按二进制读入，再交给 ``cv2.imdecode`` 解码。
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

__all__ = ["imread", "imwrite"]


def imread(path: str | Path, flags: int = cv2.IMREAD_COLOR) -> np.ndarray | None:
    """读取图像，支持中文、空格等 Unicode 路径。

    Args:
        path: 图像文件路径。
        flags: 与 ``cv2.imread`` 的 flags 含义一致，默认彩色读取。

    Returns:
        解码后的图像；文件不存在或解码失败时返回 ``None``。
    """
    path = Path(path)
    if not path.is_file():
        return None
    data = np.fromfile(str(path), dtype=np.uint8)
    if data.size == 0:
        return None
    return cv2.imdecode(data, flags)


def imwrite(path: str | Path, image: np.ndarray, params: list[int] | None = None) -> bool:
    """保存图像，支持 Unicode 路径，自动创建不存在的父目录。

    Args:
        path: 输出路径；不带扩展名时默认按 PNG 保存。
        image: 待保存的图像数组。
        params: 编码参数，如 JPEG 质量 ``[cv2.IMWRITE_JPEG_QUALITY, 95]``。

    Returns:
        是否写入成功。
    """
    path = Path(path)
    if not path.suffix:
        path = path.with_suffix(".png")
    path.parent.mkdir(parents=True, exist_ok=True)
    ok, buf = cv2.imencode(path.suffix, image, params or [])
    if not ok:
        return False
    buf.tofile(str(path))
    return True
