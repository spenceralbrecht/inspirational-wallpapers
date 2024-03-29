from PIL import Image, ImageDraw, ImageFont
import textwrap
import json
import os


def create_image_with_text(quote,
                           image_path,
                           font_size=50,
                           width=1080,
                           height=2400,
                           text_color="white",
                           font="static/RockSalt-Regular.ttf"):                           

  # Create image
  image = Image.new("RGB", (width, height), "black")

  # Load font
  font = ImageFont.truetype(font, font_size)

  # Wrap quote
  wrap_width = 60
  wrapped_text = "\n".join(textwrap.wrap(quote, width=wrap_width))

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


# Check if the "images" directory exists; if not, create it
if not os.path.exists('images'):
  os.makedirs('images')

# Load quotes from the JSON file
with open('quotes.json', 'r') as file:
  quotes = json.load(file)

# Create an image for each quote
for i, quote in enumerate(quotes):
  image_path = f'images/quote_{i}.jpg'
  create_image_with_text(quote, image_path, font_size=80, width=3456, height=2234)

