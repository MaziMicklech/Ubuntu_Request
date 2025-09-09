# Ubuntu_Request# 🖼️ Ubuntu-Inspired Image Fetcher  
*"I am because we are."*  

This Python script is inspired by the **Ubuntu philosophy** of community, sharing, and respect.  
It connects to the global community of the internet, fetches images from shared resources, and organizes them locally for later appreciation.  

---

## ✨ Features
- **Community**: Connects to the web to fetch shared images.  
- **Respect**: Handles errors gracefully without crashing.  
- **Sharing**: Saves all downloaded images in a dedicated `Fetched_Images` folder.  
- **Practicality**: Extracts the correct filename from the URL or generates one automatically.  

---

## 🛠️ Requirements
- Python 3.7+  
- [requests](https://pypi.org/project/requests/) library  

Install `requests` with:  
```bash
python -m pip install requests
```

---

## 🚀 Usage
1. Clone or download this project.  
2. Open a terminal in the project folder.  
3. Run the script:  
   ```bash
   python ubuntu_image_fetcher.py
   ```
4. Enter an image URL when prompted.  
5. The image will be downloaded and saved in a folder called **Fetched_Images**.  

---

## 📂 Example Run
```bash
Enter the image URL: https://example.com/cat.jpg
✅ Image successfully saved to: Fetched_Images/cat.jpg
```

If the URL doesn’t include a filename, the program generates one automatically, e.g.,  
```
Fetched_Images/image_f3a9c21e0a2348f0b7d91a8f0b42c0d1.jpg
```

---

## ⚠️ Error Handling
- If the connection fails, times out, or the URL is invalid, the script shows a friendly error message instead of crashing.  
Example:  
```
⚠️ Could not fetch image. Error: HTTPSConnectionPool(host='wrong-url', port=443): ...
```

---

## 🌍 Ubuntu Principles in Action
- **Community** → Connects to the wider web to access shared images.  
- **Respect** → Graceful error handling.  
- **Sharing** → Organizes all images neatly into one folder.  
- **Practicality** → A simple, useful tool for downloading images.  

---

✍️ Author: *Michel Orji*  
