import json
import os

# Step 1: List all files in the 'keep' directory
keep_directory = 'Keep'
quotes = []

for filename in os.listdir(keep_directory):
  # Step 2: Check if it's a JSON file
  if filename.endswith('.json'):
    filepath = os.path.join(keep_directory, filename)

    # Open and read the JSON file
    with open(filepath, 'r') as file:
      data = json.load(file)

      # Step 3: Check if it has a label named 'Commonplace'
      labels = data.get('labels', [])
      if any(label['name'] == 'Commonplace' for label in labels):
        # Step 4: Append the textContent to a list if it exists
        textContent = data.get('textContent')
        if textContent:
          quotes.append(textContent)
        # print(f'Adding quote {textContent}')

# Step 5: Write that list to a new JSON file called 'quotes.json'
quotes_file = 'quotes.json'
with open(quotes_file, 'w') as file:
  json.dump(quotes, file)

# Print the total number of quotes saved
print(f"{len(quotes)} quotes have been saved to {quotes_file}")
