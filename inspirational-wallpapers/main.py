from pathlib import Path

from extract_quotes import extract_quotes
from generate_images import generate_images

if __name__ == '__main__':
  project_directory = Path(__file__).resolve().parent
  quotes_file = project_directory / 'quotes.json'
  extract_quotes(project_directory / 'Keep', quotes_file)
  generate_images(quotes_file, project_directory / 'images')
