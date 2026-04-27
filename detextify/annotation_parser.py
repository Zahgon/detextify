import os
from typing import Dict, Optional, Sequence
from detextify.text_detector import TextBox


def convert_to_text_box(result: Dict) -> Optional[TextBox]:
    pass


def convert_to_text_boxes(annotation: Dict) -> Sequence[TextBox]:
    pass


def get_image_basename(annotation: Dict) -> str:
    pass
