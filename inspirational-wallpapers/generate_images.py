from PIL import Image, ImageDraw, ImageFont
import json
import os

DEFAULT_FONT = os.path.join(os.path.dirname(__file__), "static", "Roboto-Bold.ttf")


def wrap_text_to_width(text, font, max_width):
  lines = []

  for paragraph in text.splitlines() or [""]:
    if not paragraph:
      lines.append("")
      continue

    line = ""
    for word in paragraph.split():
      candidate = f"{line} {word}" if line else word
      if font.getlength(candidate) <= max_width:
        line = candidate
        continue

      if line:
        lines.append(line)
        line = ""

      segment = ""
      for character in word:
        candidate = f"{segment}{character}"
        if segment and font.getlength(candidate) > max_width:
          lines.append(segment)
          segment = character
        else:
          segment = candidate
      line = segment

    if line:
      lines.append(line)

  return "\n".join(lines)

def create_image_with_text(quote,
                           image_path,
                           font_size=50,
                           width=1080,
                           height=2400,
                           text_color="white",
                           font=DEFAULT_FONT):

  # Create image
  image = Image.new("RGB", (width, height), "black")

  # Load font
  font = ImageFont.truetype(font, font_size)

  # Keep a stable margin regardless of canvas or font size.
  wrapped_text = wrap_text_to_width(quote, font, width * 0.9)

  # Draw text off-screen first
  tmp = Image.new("RGB", (width, height))
  draw = ImageDraw.Draw(tmp)
  draw.text((0, 0), wrapped_text, font=font)

  # Get bounding box
  text_bbox = draw.textbbox((0, 0), wrapped_text, font=font)

  # Unpack and calculate size
  (x0, y0, x1, y1) = text_bbox
  text_width = x1 - x0
  text_height = y1 - y0

  # Calculate position
  x = (width - text_width) / 2
  y = (height - text_height) / 2

  # Draw text on final image
  draw = ImageDraw.Draw(image)
  draw.text((x, y), wrapped_text, fill=text_color, font=font)

  # Save image
  image.save(image_path)


def generate_images(quotes_file='quotes.json', output_dir='images', font_size=50, width=1440, height=2560):
    # Check if the output directory exists; if not, create it
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Load quotes from the JSON file
    with open(quotes_file, 'r') as file:
        quotes = json.load(file)

    # Create an image for each quote
    for i, quote in enumerate(quotes):
        image_path = os.path.join(output_dir, f'quote_{i}.jpg')
        create_image_with_text(quote, image_path, font_size=font_size, width=width, height=height)

    print(f"Generated {len(quotes)} images in the '{output_dir}' directory.")
