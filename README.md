🖼️ Ubuntu Image Fetcher
A mindful command-line tool for downloading images from the web, built with Python. It validates URLs, checks for image content, avoids duplicates, and saves images locally in a structured folder.

🚀 Features
✅ Accepts multiple image URLs via user input

🧠 Automatically detects and skips non-image content

🔁 Prevents duplicate downloads

📂 Saves images to a Fetched_Images directory

🧾 Generates unique filenames when needed

🌐 Uses a user-agent header to avoid request blocks

🛠️ Requirements
Python 3.6+

requests library

Install dependencies using:

bash
pip install requests
📦 How to Use
Clone or download this script.

Run the script in your terminal:

bash
python image_fetcher.py
When prompted, paste comma-separated image URLs:

Code
Enter comma-separated image URLs:
https://example.com/image1.jpg, https://example.com/image2.png
Images will be saved to the Fetched_Images folder in the current directory.

📁 Output
Each image is saved with its original filename (or a generated one if missing) inside:

Code
Fetched_Images/
├── image1.jpg
├── image2.png
└── image_<uuid>.jpg
⚠️ Notes
Only valid image content types (image/jpeg, image/png, etc.) are downloaded.

URLs with query parameters are sanitized for safe filenames.

Duplicate filenames are skipped to avoid overwriting.

🤝 Contribution
Feel free to fork, improve, or adapt this tool for your own use. Pull requests are welcome!
