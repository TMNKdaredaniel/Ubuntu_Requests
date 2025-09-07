# 🌿 Ubuntu Image Fetcher

A mindful, lightweight Python tool to download GIF and PNG images from the web — with care for file size, duplicates, and your digital well-being.

> “Connection strengthened. Community enriched.” ✨

---

## 📦 Features

- Downloads **only GIF and PNG** images (configurable)
- Enforces a **max file size limit** (default: 10MB)
- Automatically avoids **filename collisions** by appending `(1), (2), ...`
- Creates a dedicated `Fetched_Images/` folder for organized storage
- Graceful error handling with human-friendly messages
- Bulk download support — paste multiple URLs separated by commas

---

## ⚙️ Requirements

- Python 3.1+
- `requests` library

Install dependencies:

```bash
pip install requests
```

---

## 🚀 Usage

1. Clone or save this script as `app.py`
2. Run the script:

```bash
python app.py
```

3. When prompted, enter one or more image URLs separated by commas:

```
Please enter the URL of image, separated by commas: https://example.com/image1.png, https://example.com/image2.gif
```

4. Images will be saved to `./Fetched_Images/`

---

## 🛑 Limitations & Notes

- Only accepts `image/gif` and `image/png` MIME types by default (modify `content_type` check to add more)
- Skips files without valid `Content-Length` or if size exceeds `MAX_FILE_SIZE`
- Timeout set to 10 seconds per request
- Filenames are derived from URL path; fallback filename is `downloaded_image.jpg`
- No authentication or header customization support (yet)

---

## 📁 Output Structure

```
your-project/
├── app.py
└── Fetched_Images/
    ├── image1.png
    ├── image2.gif
    └── downloaded_image(1).jpg  ← auto-renamed to avoid conflict
```

---

## 💡 Example

Input:
```
https://media.giphy.com/media/3o7TKsQ8UQ9IjJxX7m/giphy.gif, https://example.com/banner.png
```

Output:
```
✓ Fetching: giphy.gif was a success
✓ Image saved to Fetched_Images/giphy.gif

Connection strengthened. Community enriched.

✓ Fetching: banner.png was a success
✓ Image saved to Fetched_Images/banner.png

Connection strengthened. Community enriched.
```

---

## 🧩 Customization

You can adjust these values at the top of the script:

```python
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB — change as needed
```

To support more image types, edit this line:

```python
if content_type not in ("image/gif", "image/png"):
```

Add types like `"image/jpeg"`, `"image/webp"`, etc.

---

## 🌱 Philosophy

This tool was designed not just to fetch — but to *mindfully collect*.  
It encourages intentionality: you choose what to download, and the tool respects boundaries (file size, type, errors).

Built with ❤️ for curious minds and digital gardeners.

---

## 📜 License

MIT — Use, modify, and share freely. Keep the spirit of mindful tech alive.
```

> ✨ *“Connection strengthened. Community enriched.”* — because every download is a small act of digital care.
