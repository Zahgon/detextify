"""Utility methods."""
from PIL import Image, ImageDraw
from detextify.text_detector import TextBox
from typing import List, Sequence

import itertools
import numpy as np


def draw_text_box(tb: TextBox, image: Image, outline="red"):
    """Draws a red rectangle around the text box. Modifies the array in place."""
    pass


def intersection_over_union(box1: TextBox, box2: TextBox):
    # Determine the (x, y)-coordinates of the intersection rectangle.
    pass


def multi_intersection_over_union(detected_boxes: Sequence[TextBox], gold_boxes: Sequence[TextBox]):
    """Computes average IOU across the detected boxes.

    For a particular detected box, finds the golden box with maximum IOU. Any gold box that doesn't intersect with any
    of the detected boxes contributes to the average with a 0, to penalize poor recall.

    This might not necessarily be the standard in academia, but we just need a consistent way of evaluating the quality
    of various text detectors in our pipeline.
    """
    pass


def overlap_x(box1: TextBox, box2: TextBox) -> int:
    pass


def overlap_y(box1: TextBox, box2: TextBox) -> int:
    pass


def boxes_intersect(box1: TextBox, box2: TextBox) -> bool:
    pass


def merge_nearby_boxes(boxes: Sequence[TextBox], max_distance) -> Sequence[TextBox]:
    """Merges boxes that are less than `max_distance` pixels apart on both the x and y axes."""
    pass
