# 🎬 ASCII Art Video Player

> Turn any MP4 video into a live ASCII art animation that plays right in your terminal — with synced audio.
---

## ✨ What It Does

This project converts any MP4 video into ASCII characters and plays it frame by frame directly in your terminal window — 
complete with the original audio synced in real time. It's a fun way to learn about video processing, pixel manipulation, and Python libraries.

---

## 📸 Preview

```
░░░░▒▒▒▓▓▓███████▓▓▓▒▒░░ ░░▒▒▓██████▓▒░
░░▒▒▓▓████████████████▓▒░░▒▓████████▓▒░
▒▒▓▓███████████████████▓▓▓█████████▓▒░░
```

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git remote add origin https://github.com/fDarwin626/Video-to-Ascii.git
cd ascii-art-video-player
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install opencv-python moviepy pygame
```

### 4. Add your video

Drop your MP4 file into the `video/` folder and name it `Ascii_video.mp4` — or update the `video_path` variable in `main.py` to match your filename.

```
ascii-art-video-player/
├── video/
│   └── Ascii_video.mp4   ← your video goes here
├── audio/                ← auto-created when you run the script
├── main.py
└── README.md
```

### 5. Run it

```bash
python main.py
```

> 💡 **Tip:** Maximise your terminal window before running for the best experience — the ASCII art auto-scales to fill whatever size your terminal is.

---

## 🎨 ASCII Character Sets

You can change the look of the output by swapping the `ASCII_CHARS` variable in `main.py`. Here are the best options:

| Name | Characters | Best For |
|---|---|---|
| **Block Shading** ⭐ | `" ░▒▓█"` | Smoothest gradients, best overall |
| **Classic ASCII** | `" .:-=+*#%@"` | Traditional retro look |
| **Detailed Classic** | `" .'·^,:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"` | Maximum detail |
| **Minimal Dot** | `" .oO0@"` | Clean, high contrast videos |
| **Geometric** | `" +x*#"` | Abstract artistic look |
| **Dense Block** | `" ▪▫◾◽■□"` | Bold, dark videos |
| **Braille** | `" ⠁⠃⠇⠿"` | Ultra fine detail, technical look |

> Can't find the block characters on your keyboard? Copy them directly from [unicode-table.com/en/blocks/block-elements](https://unicode-table.com/en/blocks/block-elements/)

---

## 🛠️ How It Works

The project is built in 6 steps — each one is a function in `main.py`:

```
MP4 Video
    │
    ▼
① extract_audio()     — pulls the audio track out as an MP3
    │
    ▼
② load_video()        — opens the video and reads FPS, resolution, frame count
    │
    ▼
③ resize_frame()      — scales each frame to fit your terminal window exactly
    │
    ▼
④ frame_to_grayscale() — removes colour, keeps only brightness data
    │
    ▼
⑤ pixels_to_ascii()   — maps each pixel's brightness to an ASCII character
    │
    ▼
⑥ frame_to_ascii()    — master function that runs a frame through steps ③④⑤
    │
    ▼
🎬 play_ascii_animation() — plays every frame with synced audio
```

---

## 📦 Dependencies

| Library | Purpose | Install |
|---|---|---|
| `opencv-python` | Reading and resizing video frames | `pip install opencv-python` |
| `moviepy` | Extracting audio from the video | `pip install moviepy` |
| `pygame` | Playing the audio in the background | `pip install pygame` |
| `shutil` | Detecting terminal window size | Built-in — no install needed |
| `time` | Frame timing and sync | Built-in — no install needed |
| `os` | Clearing the terminal between frames | Built-in — no install needed |

---

## ⚙️ Requirements

- Python 3.10 or higher
- A maximised terminal window for best results
- Windows (uses `os.system("cls")` — change to `"clear"` for Mac/Linux)
- An MP4 video file with audio

---

## 🐧 Mac / Linux Users

Change this one line in `play_ascii_animation()`:

```python
# FIND:
os.system("cls")

# REPLACE WITH:
os.system("clear")
```

---

## 🤔 Common Issues

**Nothing happens after it loads**
Make sure your video file is in the `video/` folder and the filename matches `video_path` in `main.py`.

**Audio and video are out of sync**
This can happen on slower machines. The sync engine accounts for processing time automatically but very old hardware may still drift.

**Block characters not showing correctly**
Your terminal font may not support Unicode block elements. Switch to a font like **Cascadia Code**, **Fira Code**, or **Consolas**.

**`moov atom not found` error**
Your video file is corrupted or incomplete. Re-export or re-download the video and try again.

---

## 💡 Ideas to Extend This Project

- [ ] Add colour support using ANSI escape codes
- [ ] Add a Mac/Linux auto-detect so `cls`/`clear` switches automatically
- [ ] Export the ASCII animation as a text file
- [ ] Add a progress bar at the bottom of the terminal
- [ ] Support GIF input as well as MP4
- [ ] Build a GUI to pick the video file and character set

---

## 📚 What You'll Learn From This Project

- How video files are structured (frames, FPS, resolution)
- How OpenCV reads and processes video frame by frame
- How pixel brightness maps to visual characters
- How to sync two independent processes (audio + video) using a real-time clock
- NumPy array manipulation (`flatten`, `shape`)
- Unicode characters beyond the standard keyboard
- Python list comprehensions and string methods

---

## 🙌 Contributing

Contributions are welcome! If you have a cool ASCII character set, a bug fix, or a new feature — open a pull request.

1. Fork the repo
2. Create your branch (`git checkout -b feature/cool-thing`)
3. Commit your changes (`git commit -m 'Add cool thing'`)
4. Push to the branch (`git push origin feature/cool-thing`)
5. Open a Pull Request

---

## ⭐ Show Some Love

If this project made you smile, taught you something, or just looked cool in your terminal — **leave a star!** ⭐

It takes one second and it means a lot. Stars help other students find the project too.

[![Star this repo](https://img.shields.io/github/stars/YOUR_USERNAME/ascii-art-video-player?style=social)](https://github.com/YOUR_USERNAME/ascii-art-video-player)

---

## 📄 License

MIT License — free to use, modify, and share. See `LICENSE` for details.

---

<p align="center">Built with 😁 for students who like to build weird and fun things.</p>