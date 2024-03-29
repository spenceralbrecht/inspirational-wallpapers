# Google Keep Quotes to Phone Wallpapers

This repository provides a set of tools to extract quotes from your Google Keep notes, convert them into a JSON file, and then generate phone wallpapers for each quote. Follow the steps below to use these tools.

## Step 1: Download Your Google Keep Data via Google Takeout

1. Go to [Google Takeout](https://takeout.google.com/).
2. Deselect all services except for Google Keep.
3. Click on "Next step" and choose the file type, frequency, and destination where you want to receive your data.
4. Click on "Create export". You will be notified once the data export is ready.
5. Download the exported data, which will be in a ZIP format.

## Step 2: Upload the Data to a Replit Repl

1. Go to [Replit](https://replit.com/) and create a new Repl.
2. Extract the ZIP file containing your Google Keep data.
3. Upload the entire extracted folder to the Repl's workspace.

## Step 3: Extract Quotes from Google Keep Data

1. In the Repl, you will find a Python script named `extract_quotes.py`.
2. Run the script by clicking the "Run" button or using the command below:
   ```bash
   python extract_quotes.py
   ```
3. The script will process the Google Keep data and extract all the quotes into a single JSON file named `quotes.json`.

## Step 4: Generate Phone Wallpapers for Each Quote

1. In the Repl, you will also find another Python script named `generate_images.py`.
2. Ensure that the `quotes.json` file is present in the workspace.
3. Run the script using the command:
   ```bash
   python generate_images.py
   ```
4. The script will read each quote from the `quotes.json` file and generate a phone wallpaper for each quote. The images will be stored in the `images/` folder.

## Step 5: Download the Generated Wallpapers

1. After the `generate_images.py` script has completed running, go to the `images/` folder in the Repl's workspace.
2. Download all the generated images, and they are ready to be used as wallpapers on your phone!

## Notes

- Ensure that you have the necessary permissions to download data from Google Takeout.
- The `extract_quotes.py` script is designed to parse and extract text from Google Keep notes. Make sure your notes are in a readable text format.

## Contributing

If you would like to contribute to this project, feel free to fork the repository, make your changes, and submit a pull request. We appreciate your contributions!

---

**Note:** You need to create the `extract_quotes.py` and `generate_images.py` scripts and include them in your repository. The README assumes these scripts exist and are functional. The `extract_quotes.py` script should be able to parse the Google Keep data and extract quotes into a `quotes.json` file, while the `generate_images.py` script should read from this JSON file and generate images, similar to the code you provided earlier.