"""目标检测基础算子：边界框 IoU 与 NMS。"""

from __future__ import annotations

import numpy as np

__all__ = ["bbox_iou", "nms"]


def bbox_iou(box, boxes) -> np.ndarray:
    """计算一个框与一组框的交并比（IoU）。

    Args:
        box: 单个框 ``(x1, y1, x2, y2)``。
        boxes: ``(N, 4)`` 的框数组，格式同上。

    Returns:
        ``(N,)`` 的 IoU 数组。
    """
    box = np.asarray(box, dtype=np.float32)
    boxes = np.atleast_2d(np.asarray(boxes, dtype=np.float32))

    x1 = np.maximum(box[0], boxes[:, 0])
    y1 = np.maximum(box[1], boxes[:, 1])
    x2 = np.minimum(box[2], boxes[:, 2])
    y2 = np.minimum(box[3], boxes[:, 3])

    inter = np.clip(x2 - x1, 0, None) * np.clip(y2 - y1, 0, None)
    area_box = (box[2] - box[0]) * (box[3] - box[1])
    area_boxes = (boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])
    union = area_box + area_boxes - inter
    return np.divide(inter, union, out=np.zeros_like(inter), where=union > 0)


def nms(boxes, scores, iou_threshold: float = 0.5) -> list[int]:
    """经典非极大值抑制（按分数贪心保留）。

    Args:
        boxes: ``(N, 4)`` 的 ``xyxy`` 框。
        scores: ``(N,)`` 置信度分数。
        iou_threshold: 抑制阈值，高于该 IoU 的低分框被丢弃。

    Returns:
        保留框的下标列表，按分数从高到低排列。
    """
    boxes = np.asarray(boxes, dtype=np.float32)
    scores = np.asarray(scores, dtype=np.float32)

    order = scores.argsort()[::-1]
    keep: list[int] = []
    while order.size:
        i = int(order[0])
        keep.append(i)
        if order.size == 1:
            break
        ious = bbox_iou(boxes[i], boxes[order[1:]])
        order = order[1:][ious < iou_threshold]
    return keep
