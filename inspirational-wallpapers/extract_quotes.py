import json
import os

def extract_quotes(keep_directory='Keep', output_file='quotes.json'):
    quotes = []

    for filename in os.listdir(keep_directory):
        if filename.endswith('.json'):
            filepath = os.path.join(keep_directory, filename)
            with open(filepath, 'r') as file:
                data = json.load(file)

                labels = data.get('labels', [])
                if any(label['name'] == 'Commonplace' for label in labels):
                    textContent = data.get('textContent')
                    if textContent:
                        quotes.append(textContent)

    with open(output_file, 'w') as file:
        json.dump(quotes, file)

    print(f"{len(quotes)} quotes have been saved to {output_file}")

# Example usage:
# extract_quotes()