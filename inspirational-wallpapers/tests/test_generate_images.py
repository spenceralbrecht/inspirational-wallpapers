import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SOURCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE_ROOT))

from generate_images import DEFAULT_FONT, create_image_with_text, wrap_text_to_width


class GenerateImagesTest(unittest.TestCase):
  def test_wraps_prose_and_long_tokens_within_phone_width(self):
    width = 1440
    max_width = width * 0.9
    font = ImageFont.truetype(DEFAULT_FONT, 50)
    draw = ImageDraw.Draw(Image.new("RGB", (width, 2560)))

    for quote in [
      "A thoughtful sentence should remain fully visible on a phone wallpaper " * 4,
      "W" * 80,
    ]:
      wrapped = wrap_text_to_width(quote, font, max_width)
      for line in wrapped.splitlines():
        self.assertLessEqual(draw.textlength(line, font=font), max_width)

  def test_rendered_text_stays_inside_horizontal_margin(self):
    width = 1440
    with tempfile.TemporaryDirectory() as temp_dir:
      output = Path(temp_dir) / "quote.jpg"
      create_image_with_text("Wide words should not be clipped " * 12, output, width=width, height=2560)

      with Image.open(output) as image:
        bounds = image.convert("L").getbbox()

      self.assertIsNotNone(bounds)
      self.assertGreaterEqual(bounds[0], width * 0.04)
      self.assertLessEqual(bounds[2], width * 0.96)


if __name__ == "__main__":
  unittest.main()
