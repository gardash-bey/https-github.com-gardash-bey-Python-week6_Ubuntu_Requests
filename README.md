# Ubuntu-Inspired Image Fetcher

## Author
Gardash Bey

## Date
September 10, 2025

## Description
This Python script embodies the Ubuntu philosophy: "A person is a person through other persons." It connects you to the global community by respectfully fetching and organizing shared images from the web.

## Features
- **Multiple URLs:** Enter several image URLs (one per line) for batch downloading.
- **Community & Respect:** Handles errors gracefully, only downloads from http(s), and checks for image content.
- **Duplicate Prevention:** Uses SHA-256 hashes to avoid saving the same image twice.
- **HTTP Header Checks:** Verifies Content-Type and Content-Length before saving.
- **Organized Storage:** Images are saved in a `Fetched_Images` directory.
- **User-Friendly Messages:** Clear, Ubuntu-inspired feedback throughout.

## Usage
1. Ensure you have Python 3 and the `requests` library installed:
   ```sh
   pip install requests
   ```
2. Run the script:
   ```sh
   python ubuntu_image_fetcher.py
   ```
3. Enter image URLs (one per line). Press Enter on a blank line to finish.
4. Images will be saved in the `Fetched_Images` directory.

## Example
```
Ubuntu Image Fetcher

Enter image URLs (one per line). Enter a blank line to finish:
https://example.com/image1.jpg
https://example.com/image2.png

Images will be saved in the 'Fetched_Images' directory.

Processing: https://example.com/image1.jpg
[Community] Image saved to Fetched_Images/image1.jpg. Together, our collection grows!

Processing: https://example.com/image2.png
[Community] Image saved to Fetched_Images/image2.png. Together, our collection grows!
```

## Ubuntu Principles in Action
- **Community:** Connects to the wider web community.
- **Respect:** Handles errors gracefully and safely.
- **Sharing:** Organizes and prevents duplicate images.
- **Practicality:** Simple, real-world tool for image collection.

## License
This project is for educational purposes and inspired by the Ubuntu philosophy.
