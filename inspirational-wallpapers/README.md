# Google Keep Quotes to Phone Wallpapers

This repository provides a set of tools to extract quotes from your Google Keep notes, convert them into a JSON file, and then generate phone wallpapers for each quote. Follow the steps below to use these tools.

## Step 1: Download Your Google Keep Data via Google Takeout

1. Go to [Google Takeout](https://takeout.google.com/).
2. Deselect all services except for Google Keep.
3. Click on "Next step" and choose the file type, frequency, and destination where you want to receive your data.
4. Click on "Create export". You will be notified once the data export is ready.
5. Download the exported data, which will be in a ZIP format.

## Step 2: Add the new data to the workspace

1. Extract the "takeout" ZIP file containing your Google Keep data
2. Add the `Keep` folder to the root directory here

## Step 3: Generate the images
```bash
poetry install
poetry run python main.py
```


## Step 5: Download the Generated Wallpapers

1. Download all the generated images from the `/images` folder, and they are ready to be used as wallpapers!

## Notes

- Ensure that you have the necessary permissions to download data from Google Takeout.
- The `extract_quotes.py` script is designed to parse and extract text from Google Keep notes. Make sure your notes are in a readable text format.

## Contributing

If you would like to contribute to this project, feel free to fork the repository, make your changes, and submit a pull request. We appreciate your contributions!

---

**Note:** You need to create the `extract_quotes.py` and `generate_images.py` scripts and include them in your repository. The README assumes these scripts exist and are functional. The `extract_quotes.py` script should be able to parse the Google Keep data and extract quotes into a `quotes.json` file, while the `generate_images.py` script should read from this JSON file and generate images, similar to the code you provided earlier.