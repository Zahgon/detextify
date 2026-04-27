"""Interfaces for text detection."""
from absl import logging
from dataclasses import dataclass
from typing import Sequence
from PIL import Image

import pytesseract
import time

from azure.cognitiveservices.vision.computervision import ComputerVisionClient
from azure.cognitiveservices.vision.computervision.models import OperationStatusCodes
from msrest.authentication import CognitiveServicesCredentials


@dataclass
class TextBox:
  # (x, y) is the top left corner of a rectangle; the origin of the coordinate system is the top-left of the image.
  # x denotes the vertical axis, y denotes the horizontal axis (to match the traditional indexing in a matrix).
  x: int
  y: int
  h: int
  w: int
  text: str = None


class TextDetector:
  def detect_text(self, image_filename: str) -> Sequence[TextBox]:
    pass


class AzureTextDetector(TextDetector):
  """Calls the Computer Vision endpoint from Microsoft Azure. Promises to work with images in the wild."""

  def __init__(self, endpoint, key):
    self.client = ComputerVisionClient(endpoint, CognitiveServicesCredentials(key))

  def detect_text(self, image_filename: str) -> Sequence[TextBox]:
    pass


class TesseractTextDetector(TextDetector):
  """Uses the `tesseract` OCR library from Google to do text detection."""

  def __init__(self, tesseract_path: str):
    """
    Args:
      tesseract_path: The path where the `tesseract` library is installed, e.g. "/usr/bin/tesseract".
    """
    pytesseract.pytesseract.tesseract_cmd = tesseract_path

  def detect_text(self, image_filename: str) -> Sequence[TextBox]:
    pass
