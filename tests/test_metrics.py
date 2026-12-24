import numpy as np

from vision_toolkit.metrics import bbox_iou, nms


def test_bbox_iou_identical():
    box = [0, 0, 10, 10]
    iou = bbox_iou(box, [box])
    assert np.isclose(iou[0], 1.0)


def test_bbox_iou_disjoint():
    iou = bbox_iou([0, 0, 10, 10], [[20, 20, 30, 30]])
    assert np.isclose(iou[0], 0.0)


def test_bbox_iou_partial_overlap():
    # 两个 10x10 的框重叠 5x10 区域：inter=50，union=150
    iou = bbox_iou([0, 0, 10, 10], [[5, 0, 15, 10]])
    assert np.isclose(iou[0], 50 / 150)


def test_bbox_iou_vectorized():
    iou = bbox_iou([0, 0, 10, 10], [[0, 0, 10, 10], [20, 20, 30, 30]])
    assert iou.shape == (2,)
    assert np.isclose(iou[0], 1.0) and np.isclose(iou[1], 0.0)


def test_nms_suppresses_overlapping_box():
    boxes = np.array([
        [0, 0, 10, 10],
        [1, 1, 11, 11],    # 与第一个高度重叠，应被抑制
        [50, 50, 60, 60],  # 独立框，应保留
    ])
    scores = np.array([0.9, 0.8, 0.7])
    keep = nms(boxes, scores, iou_threshold=0.5)
    assert keep == [0, 2]


def test_nms_keeps_higher_score_box():
    boxes = np.array([
        [0, 0, 10, 10],
        [1, 1, 11, 11],
    ])
    scores = np.array([0.5, 0.95])
    keep = nms(boxes, scores, iou_threshold=0.5)
    assert keep == [1]
